"""Bounded integration regressions against the authoritative native runtime."""
import hashlib
import unittest

from document_tool_adapters import bind_adapters, fnv
from execute_tool_packet import builtin_adapters
from direct_tool_command_gateway import execute_direct_tool_commands


class DocumentAdapterTests(unittest.TestCase):
    def setUp(self):
        self.sha = 'a' * 40
        self.source = {'path': 'example.md', 'sha': self.sha, 'latest_sha': self.sha}

    def invoke(self, tool, packet):
        # Exercise the actual provider and native implementation, not a stub.
        return bind_adapters(packet)[tool]({}, None)

    def currentness(self, source):
        return self.invoke('CurrentnessAudit', {'sources': [source]})

    def matrix_packet(self, *, inquiries=(), pair_count=1):
        raw = 'A x'
        proof = 'Two thresholds separated by probes 0 and 1.'
        return {'sources': [self.source], 'expected_ids': ['A'],
                'matrix': {'axes': ['tag'], 'raw': raw, 'transfer_fnv': fnv(raw)},
                'threshold': {'values': [0, 1], 'lower': 0, 'upper': 1,
                              'declared_pair_count': pair_count, 'proof': proof,
                              'proof_fnv': fnv(proof)},
                'open_coordinates': list(inquiries)}

    def test_malformed_matrix_is_isolated_before_native_invocation(self):
        for axes, raw in ((['x', 'x'], 'A x x'), ([], 'A'), ('x', 'A x'), (['x'], '')):
            with self.subTest(axes=axes, raw=raw):
                packet = {'sources': [self.source],
                          'matrix': {'axes': axes, 'raw': raw, 'transfer_fnv': fnv(raw)}}
                out = self.invoke('MultiObject', packet)
                self.assertEqual(out['status'], 'BLOCKED')
                self.assertEqual(out['adapter_provenance']['native_invocation'], 'NOT_INVOKED')
                self.assertEqual(self.invoke('CurrentnessAudit', packet)['status'], 'EXECUTED')

    def test_valid_matrix_still_reaches_native_multiobject(self):
        raw = 'A x'
        packet = {'sources': [self.source],
                  'matrix': {'axes': ['tag'], 'raw': raw, 'transfer_fnv': fnv(raw)}}
        out = self.invoke('MultiObject', packet)
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'RETURNED')

    def test_trc_native_bounded_closure_and_open_preservation(self):
        text='Verified evidence.\n'
        sha=hashlib.sha1(f'blob {len(text.encode())}\0'.encode()+text.encode()).hexdigest()
        source={'path':'a.md','sha':sha,'latest_sha':sha,'text':text,'refetched_text':text}
        check={'id':'q','source':'a.md','quote':'Verified evidence.','expected_present':True}
        packet={'sources':[source],'trc_checks':[check]}
        out=self.invoke('TRC',packet)
        self.assertEqual(out['status'],'EXECUTED')
        self.assertEqual(out['result']['certificate']['status'],'CLOSED')
        self.assertFalse(out['result']['certificate']['harvest_complete'])
        self.assertFalse(out['result']['global_harvest_complete'])
        self.assertEqual(out['result']['state']['consumed'],('q',))
        self.assertEqual(out['adapter_provenance']['semantic_coverage'],'BOUNDED_NOT_CERTIFIED')
        self.assertEqual(self.invoke('TRC',{'sources':[source]})['status'],'OPEN')
        self.assertEqual(self.invoke('TRC',{**packet,'open_coordinates':['semantic']})['status'],'OPEN')
        self.assertEqual(self.invoke('TRC',{**packet,'trc_checks':[{**check,'quote':'missing'}]})['status'],'OPEN')
        self.assertEqual(self.invoke('TRC',{**packet,'trc_checks':[{**check,'quote':'missing','expected_present':False}]})['status'],'EXECUTED')
        self.assertEqual(self.invoke('TRC',{**packet,'sources':[{**source,'latest_sha':'b'*40}]})['status'],'OPEN')
        self.assertEqual(self.invoke('TRC',{**packet,'sources':[{**source,'refetched_text':'wrong'}]})['status'],'OPEN')
        self.assertEqual(self.invoke('TRC',{**packet,'trc_checks':[check,check]})['status'],'BLOCKED')

    def test_unchanged_source_is_current(self):
        out = self.currentness(self.source)
        self.assertEqual(out['status'], 'EXECUTED')
        self.assertTrue(out['result']['complete'])
        self.assertEqual(out['result']['receipts'][0]['status'], 'CURRENT')
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'RETURNED')

    def test_changed_source_stays_open(self):
        out = self.currentness({**self.source, 'latest_sha': 'b' * 40})
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['result']['receipts'][0]['action'], 'RECONCILE_GENERATION_DELTA')
        self.assertFalse(out['result']['complete'])

    def test_missing_latest_source_stays_open(self):
        for latest in (None, ''):
            with self.subTest(latest=latest):
                out = self.currentness({**self.source, 'latest_sha': latest})
                self.assertEqual(out['status'], 'OPEN')
                self.assertFalse(out['result']['complete'])

    def test_invalid_source_identity_blocks_before_native_invocation(self):
        out = self.currentness({**self.source, 'latest_sha': 'not-a-sha'})
        self.assertEqual(out['status'], 'BLOCKED')
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'NOT_INVOKED')

    def test_matrix_assertion_with_open_inquiry_does_not_close(self):
        out = self.invoke('ASSERT', self.matrix_packet(inquiries=['unresolved evidence']))
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['result']['status'], 'OPEN')
        self.assertEqual(out['result']['state']['inquiries'], ('unresolved evidence',))
        self.assertTrue(all(v == 'TRUE' for v in out['result']['state']['world']['claim_test_status'].values()))

    def test_matrix_assertion_with_resolved_claims_closes(self):
        out = self.invoke('ASSERT', self.matrix_packet())
        self.assertEqual(out['status'], 'EXECUTED')
        self.assertEqual(out['result']['status'], 'CLOSED')
        self.assertEqual(out['adapter_provenance']['semantic_coverage'], 'BOUNDED_NOT_CERTIFIED')

    def test_false_matrix_assertion_does_not_close(self):
        out = self.invoke('ASSERT', self.matrix_packet(pair_count=2))
        self.assertEqual(out['status'], 'OPEN')
        self.assertIn('FALSE', out['result']['state']['world']['claim_test_status'].values())

    def test_quote_assertion_preserves_missing_refetch(self):
        text = 'A verified quotation.'
        raw = text.encode()
        sha = hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()
        packet = {'sources': [{'path': 'example.md', 'sha': sha, 'text': text}],
                  'assert_quotes': {'claims': [{'id': 'q', 'source': 'example.md', 'quote': text}]}}
        out = self.invoke('ASSERT', packet)
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['result']['state']['inquiries'], ('q',))

    def test_missing_assertion_input_does_not_disable_currentness(self):
        packet = {'sources': [self.source]}
        out = self.invoke('ASSERT', packet)
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'NOT_INVOKED')
        self.assertEqual(self.currentness(self.source)['status'], 'EXECUTED')

    def test_configured_gateway_preserves_unresolved_assertion(self):
        packet = self.matrix_packet(inquiries=['unresolved evidence'])
        out = execute_direct_tool_commands(['ASSERT'], adapters=bind_adapters(packet))
        self.assertEqual(out.status, 'OPEN')
        self.assertEqual(out.executions[0].recurrence_status, 'OPEN')

    def test_configured_gateway_closes_unchanged_currentness(self):
        out = execute_direct_tool_commands(['CurrentnessAudit'], adapters=bind_adapters({'sources': [self.source]}))
        self.assertEqual(out.status, 'EXECUTED')
        self.assertEqual(out.executions[0].recurrence_status, 'RELATIVE_CLOSE')


class BuiltinAdapterTests(unittest.TestCase):
    def setUp(self):
        self.packet = {'pd_frame': {'cases': [
            {'id': 'a', 'result': False, 'coordinates': {'x': 0, 'y': 0}},
            {'id': 'b', 'result': False, 'coordinates': {'x': 0, 'y': 1}},
            {'id': 'c', 'result': True, 'coordinates': {'x': 1, 'y': 0}},
            {'id': 'd', 'result': True, 'coordinates': {'x': 1, 'y': 1}},
        ], 'representations': {'xy': ['x', 'y']}},
            'prose': {'text': 'The example contains a claim.',
                      'contract': {'contract_id': 'example', 'constraints': ['AFFIRMATIVE_FIRST']}}}
        self.digest = 'fixture-packet-digest'

    def adapters(self, packet=None):
        return builtin_adapters(self.packet if packet is None else packet, self.digest)

    def test_builtin_and_explicit_bindings_remain_distinct(self):
        self.assertEqual(set(self.adapters()), {'PD', 'PDAudit', 'Prose'})
        self.assertFalse(set(self.adapters()) & set(bind_adapters({})))

    def test_pd_preserves_native_result_and_bounded_provenance(self):
        out = self.adapters()['PD']({}, None)
        self.assertEqual(out['status'], 'RELATIVE_CLOSE')
        self.assertEqual(out['result']['result']['minimal_sensitive'], {'xy': ((0,),)})
        self.assertEqual(out['execution_truth'], 'IMPLEMENTATION_EXECUTED')
        self.assertEqual(out['adapter_provenance']['semantic_coverage'], 'BOUNDED_NOT_CERTIFIED')
        self.assertIn('native:pd.run_pd', out['evidence'])
        self.assertIn('packet-sha256:' + self.digest, out['evidence'])

    def test_pdaudit_preserves_audit_controls(self):
        out = self.adapters()['PDAudit']({}, None)
        result = out['result']['result']
        self.assertEqual(out['status'], 'RELATIVE_CLOSE')
        self.assertEqual(result['minimal_sensitive'], {'xy': ((0,),)})
        self.assertEqual(result['kappa_A'], {'case_count': 4})
        self.assertEqual(result['kappa_Lambda'], {'representation_names': ['xy']})
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'RETURNED')
        self.assertIn('native:pd_audit.run_pd_audit', out['evidence'])

    def test_missing_builtin_inputs_preserve_open_without_invocation(self):
        for tool, blocker in [('PD', 'PD_FRAME_REQUIRED'), ('PDAudit', 'PD_FRAME_REQUIRED'),
                              ('Prose', 'PROSE_TEXT_AND_CONTRACT_REQUIRED')]:
            with self.subTest(tool=tool):
                out = self.adapters({})[tool]({}, None)
                self.assertEqual(out['status'], 'OPEN')
                self.assertEqual(out['blocker'], blocker)
                self.assertEqual(out['adapter_provenance']['native_invocation'], 'NOT_INVOKED')

    def test_invalid_pd_frame_does_not_prevent_independent_prose_binding(self):
        packet = {**self.packet, 'pd_frame': {'cases': [self.packet['pd_frame']['cases'][0]] * 2,
                                              'representations': {'xy': ['x', 'y']}}}
        adapters = self.adapters(packet)
        for tool in ('PD', 'PDAudit'):
            with self.subTest(tool=tool), self.assertRaisesRegex(ValueError, 'DUPLICATE_PD_CASE_ID'):
                adapters[tool]({}, None)
        self.assertEqual(adapters['Prose']({}, None)['adapter_provenance']['native_invocation'], 'RETURNED')

    def test_prose_cannot_certify_host_supplied_semantic_pass_labels(self):
        packet = {**self.packet, 'prose': {**self.packet['prose'], 'evidence': {
            'semantic_preservation': 'PASS', 'earned_claim_strength': 'PASS',
            'no_unsupported_inflation': 'PASS', 'evidence': ['unverified host label']}}}
        out = self.adapters(packet)['Prose']({}, None)
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['result']['status'], 'OPEN')
        self.assertIn('SEMANTIC_PRESERVATION_RECEIPT_REQUIRED', out['result']['residuals'])
        self.assertEqual(out['adapter_provenance']['native_invocation'], 'RETURNED')

    def test_prose_binds_source_review_but_does_not_promote_pass(self):
        from document_tool_adapters import digest
        body='Review: reader load fails. Semantic preservation reported PASS.'
        sha=hashlib.sha1(f'blob {len(body.encode())}\0'.encode()+body.encode()).hexdigest()
        spec={'text':'A claim.','contract':{'contract_id':'review','constraints':['READER_LOAD']}}
        spec['review_observations']={
            'candidate_sha256':hashlib.sha256(spec['text'].encode()).hexdigest(),
            'contract_sha256':digest(spec['contract']),
            'findings':[{'field':'reader_load','status':'FAIL','source':'review.md','quote':'reader load fails'},
                        {'field':'semantic_preservation','status':'PASS','source':'review.md','quote':'Semantic preservation reported PASS'}]}
        packet={'prose':spec,'sources':[{'path':'review.md','sha':sha,'latest_sha':sha,'text':body}]}
        out=self.adapters(packet)['Prose']({},None)
        self.assertEqual(out['status'],'OPEN')
        self.assertEqual(out['result']['status'],'REPAIR_REQUIRED')
        self.assertEqual(out['review_reports'][1]['admitted_status'],'OPEN')
        self.assertEqual(out['result']['review_reports'],out['review_reports'])
        self.assertTrue(any(v['code']=='READER_LOAD_REPAIR_REQUIRED' for v in out['result']['violations']))
        self.assertEqual(out['adapter_provenance']['native_invocation'],'RETURNED')
        spec['review_observations']['candidate_sha256']='0'*64
        out=self.adapters(packet)['Prose']({},None)
        self.assertEqual(out['status'],'BLOCKED')
        self.assertEqual(out['adapter_provenance']['native_invocation'],'NOT_INVOKED')

    def test_prose_retains_native_constraint_violation(self):
        packet = {**self.packet, 'prose': {**self.packet['prose'], 'text': 'It is not merely a detail.'}}
        out = self.adapters(packet)['Prose']({}, None)
        self.assertEqual(out['status'], 'OPEN')
        self.assertEqual(out['result']['status'], 'REPAIR_REQUIRED')
        self.assertTrue(any(v['code'] == 'NOT_MERELY' for v in out['result']['violations']))

    def test_builtin_gateway_preserves_native_closure_and_open(self):
        for tool, expected, recurrence in [('PD', 'EXECUTED', 'RELATIVE_CLOSE'),
                                           ('PDAudit', 'EXECUTED', 'RELATIVE_CLOSE'),
                                           ('Prose', 'OPEN', 'OPEN')]:
            with self.subTest(tool=tool):
                out = execute_direct_tool_commands([tool], adapters=self.adapters())
                self.assertEqual(out.status, expected)
                self.assertEqual(out.executions[0].recurrence_status, recurrence)


class DocumentObservationTests(unittest.TestCase):
    @staticmethod
    def blob(body):
        raw=body.encode()
        return hashlib.sha1(f'blob {len(raw)}\0'.encode()+raw).hexdigest()

    def packet(self):
        body='Goal: repair broken links.\nRole: navigation.\n'
        previous='Goal: repair broken links.\nRole: old navigation.\n'
        sha=self.blob(body)
        return {
            'sources':[{'path':'a.md','sha':sha,'latest_sha':sha,'text':body}],
            'document_observations':{'target':'a.md','observations':[
                {'id':'goal','source':'a.md','quote':'Goal: repair broken links.',
                 'interpretation':'Explicit governing goal.'}],
                'previous':{'path':'a.md','text':previous,'sha':self.blob(previous)}},
            'goal_candidates':[{'id':'g','goal':{'X':'a.md','T':'repair broken links',
                'I':'readable navigation','Sigma':'all specified links resolve'},
                'constraints':['preserve content'],'evidence':['goal'],
                'grounded':True,'authority_typed':True,'determinate_enough':True,
                'authority_basis':'Document explicit goal',
                'determination_basis':'Goal line controls exact operation'}],
        }

    def call(self,tool,packet):
        return bind_adapters(packet)[tool]({},None)

    def test_native_mt_observes_delta_without_semantic_promotion(self):
        out=self.call('MT',self.packet())
        self.assertEqual(out['status'],'OPEN')
        self.assertEqual(out['adapter_provenance']['native_invocation'],'RETURNED')
        self.assertEqual(out['result']['mt_result']['change']['changed_spans'],
                         [{'operation':'replace','before':[1,2],'after':[1,2]}])
        self.assertIn('FULL_DOCUMENT_SEMANTIC_COVERAGE_OPEN',out['result']['open_objects'])

    def test_mt_dispatches_configured_pd_pdaudit_and_mta_before_unbound_nested_mt(self):
        packet=self.packet()
        packet['open_coordinates']=['goal-difference']
        packet['document_observations']['observations'].append(
            {'id':'role','source':'a.md','quote':'Role: navigation.',
             'interpretation':'Explicit role.'})
        packet['semantic_pd_frames']={'goal-difference':{
            'cases':[{'id':'a','result':False,'coordinates':{'x':0},'evidence':['role']},
                     {'id':'b','result':True,'coordinates':{'x':1},'evidence':['goal']}],
            'representations':{'x':['x']}}}
        out=execute_direct_tool_commands(['MT'],adapters=bind_adapters(packet))
        self.assertEqual(out.status,'OPEN')
        native=out.executions[0].result
        runs=native['semantic_stage_runs']
        self.assertEqual([(r['tool_id'],r['status']) for r in runs[:4]],
                         [('PD','RELATIVE_CLOSE'),('PDAudit','RELATIVE_CLOSE'),('MTA','RELATIVE_CLOSE'),('MT','OPEN')])
        for run in runs[:2]:
            self.assertEqual(run['native_invocation'],'RETURNED')
            self.assertEqual(run['configured']['executions'][0]['recurrence_engine'],'HF002')
            self.assertEqual(run['configured']['executions'][0]['status'],'RELATIVE_CLOSE')
            self.assertEqual(run['configured']['executions'][0]['result']['result']['minimal_sensitive'],{'x':((0,),)})
        mta=runs[2]['configured']['executions'][0]
        self.assertEqual(runs[2]['native_invocation'],'RETURNED')
        self.assertEqual(mta['recurrence_engine'],'HF002')
        self.assertEqual(mta['result']['result']['FactorBasis'],{'x':[['x']]})
        self.assertIn('goal-difference',native['open_objects'])
        self.assertIn('FULL_DOCUMENT_SEMANTIC_COVERAGE_OPEN',native['open_objects'])
        self.assertFalse(any(r['material'] for r in native['semantic_receipts']))
        goal=execute_direct_tool_commands(['GOAL'],adapters=bind_adapters(packet))
        self.assertEqual(goal.executions[0].result['native']['status'],'CLOSED_RELATIVE')
        self.assertEqual(goal.executions[0].result['mt_preflight']['status'],'OPEN')

    def test_mt_rejects_unlocated_pd_case_and_global_coverage_frame(self):
        packet=self.packet()
        packet['open_coordinates']=['goal-difference']
        frame={'cases':[{'id':'a','result':True,'coordinates':{'x':0},'evidence':['absent']}],
               'representations':{'x':['x']}}
        packet['semantic_pd_frames']={'goal-difference':frame}
        out=self.call('MT',packet)
        self.assertEqual(out['status'],'BLOCKED')
        self.assertEqual(out['adapter_provenance']['native_invocation'],'NOT_INVOKED')
        packet['semantic_pd_frames']={'FULL_DOCUMENT_SEMANTIC_COVERAGE_OPEN':frame}
        self.assertEqual(self.call('MT',packet)['status'],'BLOCKED')

    def test_goal_uses_actual_configured_mt_preflight(self):
        out=execute_direct_tool_commands(['GOAL'],adapters=bind_adapters(self.packet()))
        self.assertEqual(out.status,'EXECUTED')
        result=out.executions[0].result
        self.assertEqual(result['native']['status'],'CLOSED_RELATIVE')
        self.assertEqual(result['mt_preflight']['status'],'OPEN')
        self.assertIn('MT_PREFLIGHT:OPEN',result['native']['evidence'])

    def test_malformed_or_stale_evidence_does_not_invoke_native(self):
        for case in ('quote','blob','stale','previous','ambiguous'):
            with self.subTest(case=case):
                packet=self.packet()
                if case=='quote':
                    packet['document_observations']['observations'][0]['quote']='absent'
                elif case=='blob':
                    packet['sources'][0]['text']+='bad'
                elif case=='stale':
                    packet['sources'][0]['latest_sha']='b'*40
                elif case=='previous':
                    packet['document_observations']['previous']['path']='b.md'
                else:
                    packet['matrix']={}
                out=self.call('MT',packet)
                self.assertEqual(out['status'],'OPEN' if case=='stale' else 'BLOCKED')
                self.assertEqual(out['adapter_provenance']['native_invocation'],'NOT_INVOKED')

    def test_plural_goals_remain_open(self):
        import copy
        packet=self.packet()
        second=copy.deepcopy(packet['goal_candidates'][0])
        second['id']='g2'
        second['goal']['T']='different'
        packet['goal_candidates'].append(second)
        out=self.call('GOAL',packet)
        self.assertEqual(out['result']['native']['blocker'],'PLURAL_GOVERNING_GOALS')

    def test_missing_or_bad_goal_input_does_not_suppress_mt(self):
        for missing in (True,False):
            with self.subTest(missing=missing):
                packet=self.packet()
                if missing:
                    del packet['goal_candidates']
                else:
                    packet['goal_candidates'][0]['evidence']=['absent']
                self.assertEqual(self.call('GOAL',packet)['adapter_provenance']['native_invocation'],'NOT_INVOKED')
                self.assertEqual(self.call('MT',packet)['adapter_provenance']['native_invocation'],'RETURNED')

    def test_original_finite_mt_route_is_preserved(self):
        packet={'sources':[{'path':'example.md','sha':'a'*40}],'expected_ids':['A'],
            'matrix':{'axes':['tag'],'raw':'A x','transfer_fnv':fnv('A x')},
            'threshold':{'values':[0,1],'lower':0,'upper':1,'baseline_probes':[0],
                'declared_pair_count':1,'proof':'two thresholds','proof_fnv':fnv('two thresholds')},
            'open_coordinates':['not certified']}
        self.assertEqual(self.call('MT',packet)['adapter_provenance']['native_invocation'],'RETURNED')



class SourceRelationshipAdapterTests(unittest.TestCase):
    def packet(self):
        import hashlib
        sources=[]
        for path,body in [('a.md','[B](b.md) [C](c.md)'),('b.md','[C](c.md)'),('c.md','[A](a.md)')]:
            sha=hashlib.sha1(f'blob {len(body.encode())}\0'.encode()+body.encode()).hexdigest()
            sources.append({'path':path,'sha':sha,'latest_sha':sha,'text':body})
        return {'command':['Architecture','MultiObject'],'sources':sources,
                'source_relationships':{'paths':['a.md','b.md','c.md']}}

    def test_source_relationships_reach_both_configured_native_tools(self):
        from direct_tool_command_gateway import execute_direct_tool_commands
        from document_tool_adapters import bind_adapters
        packet=self.packet()
        adapters=bind_adapters(packet)
        arch=execute_direct_tool_commands(['Architecture'],adapters=adapters)
        self.assertEqual(arch.status,'OPEN')
        report=arch.executions[0].result['result']
        self.assertEqual(report['InteractionState']['diagnostic_candidates']['internal_cycles'],
                         [['a.md','b.md','c.md']])
        self.assertEqual(report['InteractionState']['diagnostic_candidates']['declared_execution_cycles'],[])
        self.assertEqual(len(report['SourceReferenceBasis']['references']),4)
        mo=execute_direct_tool_commands(['MultiObject'],adapters=adapters)
        self.assertEqual(mo.status,'OPEN')
        native=mo.executions[0].result
        self.assertEqual(len(native['state']['pair_routes']),3)
        self.assertTrue(all(r['status']=='PAIRWISE_RECOVERABLE' for r in native['state']['residuals']))
        self.assertTrue(any(f['relation_type']=='DECLARED_REFERENCE_CYCLE'
                            for f in native['state']['joint_route']['findings']))
        self.assertEqual(len(native['SourceReferenceBasis']['references']),4)

    def test_invalid_source_relationships_are_not_invoked(self):
        from document_tool_adapters import bind_adapters
        for field,value in [('latest_sha','0'*40),('text','changed')]:
            packet=self.packet()
            packet['sources'][0][field]=value
            for tool in ('Architecture','MultiObject'):
                out=bind_adapters(packet)[tool]({},None)
                self.assertEqual(out['status'],'OPEN' if field=='latest_sha' else 'BLOCKED')
                self.assertEqual(out['adapter_provenance']['native_invocation'],'NOT_INVOKED')


class FiniteArchitectureAdapterTests(unittest.TestCase):
    def packet(self):
        source={'path':'example.md','sha':'a'*40}
        evidence={'source_path':source['path'],'source_sha':source['sha'],'locator':'L1','basis':'explicit frame'}
        return {'sources':[source],'architecture_interventions':{
            'components':['A'],'obligations':['q'],'baseline_ids':['base'],'authority':evidence,
            'observations':[{'id':i,'context':'ctx','state':[v],'satisfied':s,'protected':['stable'],'evidence':evidence}
                            for i,v,s in [('base','0',[]),('changed','1',['q'])]],
            'candidates':[{'id':'candidate','observation_ids':['changed']}]}}
    def test_finite_route_reaches_configured_native_architecture(self):
        packet=self.packet()
        out=execute_direct_tool_commands(['Architecture'],adapters=bind_adapters(packet))
        execution=out.executions[0]
        self.assertEqual(execution.status,'OPEN')
        self.assertEqual(execution.result['result']['SuccessorFrontier'],('candidate',))
        self.assertEqual(execution.adapter_provenance['adapter_provenance']['native_invocation'],'RETURNED')
    def test_finite_route_rejects_mixed_input(self):
        packet=self.packet()
        packet['architecture_graph']={}
        out=bind_adapters(packet)['Architecture']({},None)
        self.assertEqual(out['status'],'BLOCKED')
        self.assertEqual(out['adapter_provenance']['native_invocation'],'NOT_INVOKED')

if __name__ == '__main__':
    unittest.main()


class FiniteMTAFrameTests(unittest.TestCase):
    def frame(self,rows,fields):
        return {'cases':[{'id':str(i),'coordinates':dict(zip(fields,coords)),'result':r,'evidence':['e']} for i,(coords,r) in enumerate(rows)],'representations':{'r':fields}}

    def test_minimal_projections_and_replay(self):
        from document_tool_adapters import _finite_mta_frame
        out=_finite_mta_frame(self.frame([((0,0,7),False),((1,1,7),True)],['x','y','z']),{'e':{'quote':'verified'}})
        self.assertEqual(out['status'],'RELATIVE_CLOSE')
        result=out['result']
        self.assertEqual(result['FactorBasis'],{'r':[['x'],['y']]})
        self.assertTrue(all(len(model['rows'])==2 for model in result['Model']['r']))
        self.assertEqual(result['MaterialDeltas'],[])
        self.assertTrue(result['VerificationObligations'])

    def test_collapse_and_constant_models(self):
        from document_tool_adapters import _finite_mta_frame
        out=_finite_mta_frame(self.frame([((0,),0),((0,),1)],['x']),{})
        self.assertEqual(out['status'],'OPEN')
        self.assertEqual(out['result']['Residual'],{'r':[('0','1')]})
        out=_finite_mta_frame(self.frame([((0,),1),((1,),1)],['x']),{})
        self.assertEqual(out['status'],'RELATIVE_CLOSE')
        self.assertEqual(out['result']['FactorBasis'],{'r':[[]]})

    def test_invalid_evidence_and_resource_bounds(self):
        from document_tool_adapters import _finite_mta_frame
        with self.assertRaisesRegex(ValueError,'EVIDENCE'):
            _finite_mta_frame(self.frame([((0,),0)],['x']),{'other':{}})
        f=self.frame([((0,)*11,0)],list('abcdefghijk'))
        self.assertEqual(_finite_mta_frame(f,{})['blocker'],'MTA_FINITE_FRAME_RESOURCE_LIMIT')
        f=self.frame([((0,),0)],['x'])
        f['cases'][0]['result']={'not':'scalar'}
        self.assertEqual(_finite_mta_frame(f,{})['status'],'OPEN')

    def test_against_independent_bruteforce_random_frames(self):
        import itertools, random
        from document_tool_adapters import _finite_mta_frame
        rng=random.Random(317)
        for _ in range(100):
            fields=list('abcd')
            rows=[(tuple(rng.randrange(2) for _ in fields),rng.randrange(3)) for _ in range(8)]
            out=_finite_mta_frame(self.frame(rows,fields),{})
            valid=[]
            for n in range(5):
                for subset in itertools.combinations(range(4),n):
                    if any(set(p)<=set(subset) for p in valid):
                        continue
                    table={}
                    ok=True
                    for coords,result in rows:
                        key=tuple(coords[i] for i in subset)
                        if key in table and table[key]!=result:
                            ok=False
                            break
                        table[key]=result
                    if ok:
                        valid.append(subset)
            self.assertEqual({tuple(p) for p in out['result']['FactorBasis']['r']},
                             {tuple(fields[i] for i in p) for p in valid})
            self.assertEqual(out['status']=='RELATIVE_CLOSE',bool(valid))
