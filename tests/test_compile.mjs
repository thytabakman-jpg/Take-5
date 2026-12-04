import {digest,snapshot,decompile} from '../runtime/compile_decompiler.mjs';
import {dependency} from '../runtime/compile_dependencies.mjs';
import {verify} from '../runtime/compile_verify.mjs';
function tests(digest,snapshot,decompile,dependency,verify){
  let n=0;function check(ok,msg){if(!ok)throw Error("FAIL: "+msg);n++;}
  // Synthetic evidence checks the schema and byte binding; it is not a semantic oracle.
  function withEvidence(input){
    const semanticEvidence={};
    for(const u of input.decomposition.units){
      const d=input.dispositions[u.id];if(d?.kind!=="semantic")continue;
      const target=input.after[d.target],span=target.slice(d.start,d.end);
      semanticEvidence[u.id]={beforeDigest:snapshot(input.before),afterDigest:snapshot(input.after),sourceDigest:digest(u.text),targetDigest:digest(span),target:d.target,start:d.start,end:d.end,finding:"PRESERVED",reviewer:"fixture-author",independentReviewer:"fixture-checker",reviewReference:"synthetic fixture review",segments:[{sourceStart:0,sourceEnd:u.text.length,targetStart:d.start,targetEnd:d.end,sourceQuote:u.text,targetQuote:span,correspondence:"fixture correspondence"}]};
    }
    return {...input,semanticEvidence};
  }
  check(digest("")==="e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","sha empty");
  check(digest("abc")==="ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","sha abc");
  const a="o/r:old/A.md",b="o/r:keep/B.md",c="o/r:index.md",x="o/other:README.md",z="o/r:source.md";
  const before={[a]:"# Original\n\nFacts.\n\n[Source](../source.md)\n",[b]:"# Retained\n\nFacts.\n",[c]:"[Old](old/A.md#original)\n",[x]:"[Old](https://github.com/o/r/blob/main/old/A.md#original)\n",[z]:"Evidence.\n"};
  const d=decompile({files:before,history:[{id:"old-revision",text:"Historical.\n"}]});
  check(d.units.filter(u=>u.source===a).map(u=>u.text).join("")===before[a],"lossless round trip");
  check(d.exactGroups.some(g=>g.length===2),"duplicates");
  check(!decompile({files:before,maxPairs:0}).comparisonComplete,"bounded pair comparisons");
  check(decompile({files:{[a]:"```md\n# not a heading\n```\n"}}).units[0].kind==="code","fenced code");
  const moves={[a]:b},anchors={[a+"#original"]:b+"#retained"};
  const prep=dependency({before,moves,anchors});
  check(prep.edits[c].includes("keep/B.md#retained"),"relative inbound link");
  check(prep.edits[x].includes("keep/B.md#retained"),"cross repo");
  check(dependency({before,moves}).issues.some(i=>i.kind==="ANCHOR_MAPPING_REQUIRED"),"missing anchor");
  const after={...before,[b]:"# Retained\n\nFacts.\n\n[Source](../source.md)\n",[c]:prep.edits[c],[x]:prep.edits[x]};delete after[a];
  const audit=dependency({before,after,moves,anchors,mode:"audit"});
  check(audit.status==="SUPPORTED_REFERENCES_VERIFIED",JSON.stringify(audit.issues));
  const wrong={...after,[c]:"[Wrong](keep/B.md#missing)\n"};
  check(dependency({before,after:wrong,moves,anchors,mode:"audit"}).status==="OPEN","wrong anchor");
  check(dependency({before,after:{...after,[z]:"`old/A.md`\n"},moves,anchors,mode:"audit"}).issues.some(i=>i.kind==="RETIRED_PATH_LITERAL_REVIEW"),"code path residual");
  const dispositions={};for(const u of d.units){if(u.kind==="separator"||after[u.source]===before[u.source]&&!u.historical)continue;const target=u.source===a?b:u.source;
    if(u.historical){dispositions[u.id]={kind:"historical",reference:"https://github.com/o/r/blob/"+"a".repeat(40)+"/old/A.md",reviewed:true,rationale:"Preserved historical witness"};continue;}
    const start=after[target].indexOf(u.text);dispositions[u.id]=start>=0?{kind:"exact",target,start,end:start+u.text.length}:{kind:"semantic",target,start:0,end:after[target].length,reviewed:true,rationale:"Reviewer accepted reformulation and reference mapping"};
  }
  const input=withEvidence({before,after,decomposition:d,dependencyReport:audit,dispositions,retire:[a],allowedChanges:[b,c,x],history:[{id:"old-revision",text:"Historical.\n"}],scopeReview:{complete:true,evidence:"Fixture scope and references reviewed."}});
  check(verify(input).status==="READY_FOR_PUBLICATION",JSON.stringify(verify(input).issues));
  const semanticId=Object.keys(input.semanticEvidence)[0],ev=input.semanticEvidence[semanticId];
  check(verify({...input,semanticEvidence:{}}).issues.includes("INDEPENDENT_SEMANTIC_EVIDENCE_REQUIRED:"+semanticId),"review flag alone cannot clear semantic mapping");
  const altered=e=>({...input,semanticEvidence:{...input.semanticEvidence,[semanticId]:e}});
  check(verify(altered({...ev,independentReviewer:ev.reviewer})).status==="OPEN","same reviewer cannot attest independent verification");
  check(verify(altered({...ev,afterDigest:"wrong"})).status==="OPEN","stale semantic review");
  check(verify(altered({...ev,segments:[{...ev.segments[0],targetQuote:"unrelated"}]})).status==="OPEN","target quotation mismatch");
  check(verify(altered({...ev,segments:[]})).status==="OPEN","unmapped source unit");
  check(verify(input).semanticAssurance==="HOST_REVIEW_EVIDENCE_ADMITTED_NOT_SEMANTIC_PROOF","semantic evidence is not computational proof");
  check(verify({...input,dispositions:{}}).status==="OPEN","missing coverage");
  check(verify({...input,after:wrong}).status==="OPEN","stale audit");
  check(verify({...input,retire:[]}).issues.includes("UNAUTHORIZED_DELETION:"+a),"unauthorized deletion");
  check(verify({...input,allowedChanges:[]}).issues.includes("UNAUTHORIZED_EDIT:"+b),"unauthorized edit");
  check(verify({...input,publication:{revision:"a".repeat(40),baseDigest:snapshot(before),files:after}}).status==="PUBLISHED_SNAPSHOT_MATCHED","publication match");
  check(verify({...input,publication:{revision:"a".repeat(40),baseDigest:snapshot(before),files:wrong}}).status==="OPEN","publication mismatch");
  check(verify({...input,scopeReview:null}).status==="OPEN","scope gate");
  const tampered={...d,units:d.units.filter(u=>u.source!==a)};check(verify({...input,decomposition:tampered}).status==="OPEN","source coverage tampering");
  const scoped=decompile({files:before,targets:[a,b]});
  check(scoped.sources.length===2&&scoped.sourceDigest===snapshot(before),"target-only decomposition with full snapshot identity");
  const minimal={...input,decomposition:scoped,history:[],dispositions:Object.fromEntries(Object.entries(dispositions).filter(([k])=>scoped.units.some(u=>u.id===k&&u.kind==="heading"&&u.source===a)))};
  // The unique facts, unchanged survivor heading and unchanged source reference are matched automatically.
  const minResult=verify(minimal);
  check(minResult.status==="READY_FOR_PUBLICATION",JSON.stringify(minResult.issues));
  check(minResult.autoExact.length>=2&&minResult.mechanicalEdits.length===2,"automatic exact and mechanical edit receipts");
  const residualAfter={...after,[z]:"Evidence.\n\nHistorical mention of old/A.md.\n"};
  const residual=dependency({before,after:residualAfter,moves,anchors,mode:"audit"});
  const issue=residual.issues.find(i=>i.kind==="RETIRED_PATH_LITERAL_REVIEW");
  check(!!issue,"literal requires review");
  const literalReviews=[{source:issue.source,target:issue.target,contentDigest:issue.contentDigest,reviewed:true,rationale:"Historical mention, not an operative dependency."}];
  check(dependency({before,after:residualAfter,moves,anchors,literalReviews,mode:"audit"}).status==="SUPPORTED_REFERENCES_VERIFIED","reviewed benign literal");
  check(dependency({before,after:{...residualAfter,[z]:residualAfter[z]+"changed"},moves,anchors,literalReviews,mode:"audit"}).status==="OPEN","stale literal review");
  check(dependency({before,after:{...after,[z]:"[New](missing.md)\n"},moves,anchors,mode:"audit"}).issues.some(i=>i.kind==="NEW_UNRESOLVED_INTERNAL_TARGET"),"new unresolved internal reference");
  check(verify({...minimal,after:{...after,[z]:"Changed evidence."}}).issues.some(i=>i==="UNDECOMPOSED_CHANGED_SOURCE:"+z),"unreviewed collateral change");
  const discovery=decompile({mode:"discover",files:{[a]:"Shared evidence and claims.",[b]:"Shared evidence and claims.",[c]:"Shared evidence and claims plus novel argument.",[z]:"Unrelated."},threshold:.2});
  check(discovery.exactGroups.some(g=>g.includes(a)&&g.includes(b)),"file-level exact groups");
  check(discovery.groups.some(g=>g.includes(a)&&g.includes(c)),"candidate clusters");
  check(decompile({mode:"discover",files:before,maxPairs:0}).budgetHit,"discovery budget");
  const layered=decompile({files:{[a]:"# Evidence\n\nA claim and its evidence.\n"},history:[{id:"h1",file:a,order:1,text:"Old fact.\n"},{id:"h2",file:a,order:2,text:"New fact.\n"}]});
  check(layered.working.consolidated.includes("A claim and its evidence.")&&layered.working.layered.includes("semantic:evidence"),"working views");
  check(Object.values(layered.layerByUnit).some(tags=>tags.includes("semantic:claims")&&tags.includes("semantic:evidence")),"multilabel layers");
  check(layered.historicResidual.length===2&&layered.historicalChanges.length===2,"historical changes");
  check(!decompile({files:before,includeWorking:false}).working,"compact registry");
  const idx=dependency({before,mode:"index",roots:[a]});
  check(idx.closure[a].incoming.includes(c)&&idx.closure[a].outgoing.includes(z),"bidirectional closure");
  const cached=dependency({before,moves,anchors,referenceIndex:idx.index});
  check(cached.indexStats.reused===Object.keys(before).length&&JSON.stringify(cached.edits)===JSON.stringify(prep.edits),"cache reuse");
  check(!cached.index&&!!dependency({before,moves,anchors,referenceIndex:idx.index,includeIndex:true}).index,"compact dependency receipts");
  const changedIndex=dependency({before:{...before,[z]:"New evidence."},mode:"index",referenceIndex:idx.index});
  check(changedIndex.indexStats.parsed===1&&changedIndex.indexStats.reused===Object.keys(before).length-1,"incremental index refresh");
  const iBefore={[a]:"[B](../keep/B.md)\n",[b]:"Facts.\n"},iAfter={[b]:"Facts.\n"},iMoves={[a]:b};
  const open=dependency({before:iBefore,after:iAfter,moves:iMoves,mode:"audit"}),edge=open.issues.find(q=>q.kind==="REFERENCE_NOT_PRESERVED");
  check(!!edge,"internalized link requires decision");
  const rr={edgeId:edge.id,beforeDigest:open.beforeDigest,afterDigest:open.afterDigest,mappingDigest:edge.mappingDigest,kind:"internalise",reviewed:true,authorization:"Fixture approved",rationale:"The destination is now the same document"};
  check(dependency({before:iBefore,after:iAfter,moves:iMoves,mode:"audit",relationshipReviews:[rr]}).status==="SUPPORTED_REFERENCES_VERIFIED","reviewed internalization");
  check(dependency({before:iBefore,after:{[b]:"Changed facts."},moves:iMoves,mode:"audit",relationshipReviews:[rr]}).status==="OPEN","stale relationship review");
  check(dependency({before:iBefore,after:iAfter,moves:iMoves,mode:"audit",relationshipReviews:[{...rr,authorization:""}]}).status==="OPEN","unauthorized relationship review");
  const inv="o/r:inventory.json",ib={...before,[inv]:JSON.stringify({count:3,entries:[{path:a,description:"one"},{path:b,description:"one"},{path:a,description:"two"}]})};
  const ir=dependency({mode:"inventory",before:ib,moves,specs:[{source:inv}]});const ia={...after,[inv]:ir.edits[inv]};
  check(JSON.parse(ir.edits[inv]).count===2&&JSON.parse(ir.edits[inv]).entries.some(q=>q.description==="two"),"inventory preserves distinct metadata");
  const iva=dependency({mode:"inventory",before:ib,after:ia,moves,specs:[{source:inv}]});
  check(iva.status==="INVENTORY_VERIFIED","inventory verification");
  check(dependency({mode:"inventory",before:ib,after:{...ia,[inv]:"{}"},moves,specs:[{source:inv}]}).status==="OPEN","inventory tamper");
  const ibd=decompile({files:ib,targets:[a,b]});const iba=dependency({before:ib,after:ia,moves,anchors,mode:"audit"});
  const ivinput=withEvidence({...minimal,before:ib,after:ia,decomposition:ibd,dependencyReport:iba,allowedChanges:[b,c,x,inv],inventoryReports:[iva]});
  check(verify(ivinput).status==="READY_FOR_PUBLICATION",JSON.stringify(verify(ivinput).issues));
  check(verify({...ivinput,inventoryReports:[]}).status==="OPEN","inventory receipt required");
  const provInput={...input,requireProvenance:true,sourceRevisions:{"o/r":"a".repeat(40),"o/other":"b".repeat(40)}};
  const prov=verify(provInput);
  check(prov.status==="READY_FOR_PUBLICATION"&&prov.provenance.records.some(q=>q.source===a),"provenance manifest");
  check(verify({...provInput,publication:{revision:"a".repeat(40),baseDigest:snapshot(before),files:after}}).status==="OPEN","publication requires durable provenance");
  check(verify({...provInput,publication:{revision:"a".repeat(40),baseDigest:snapshot(before),files:after},provenanceStorage:{reference:"fixture immutable record",text:JSON.stringify(prov.provenance)}}).status==="PUBLISHED_SNAPSHOT_MATCHED","durable provenance match");
  check(verify({...provInput,sourceRevisions:{}}).status==="OPEN","missing source revision");
  check(verify({...input,dependencyReport:{...audit,moves:{}}}).status==="OPEN","retirement mapping consistency");

  // Consolidate-first regression: materialise, delete, redirect, then reorganise.
  {
    const a="o/r:old/A.md",b="o/r:keep/B.md",c="o/r:index.md",x="o/other:README.md",e="o/r:old/evidence.md";
    const before={[a]:"# Original\n\nSame fact.\n\n[Evidence](evidence.md)\n",[b]:"# Retained\n\nSame fact.\n",[c]:"[Old](old/A.md#original)\n",[x]:"[Old](https://github.com/o/r/blob/main/old/A.md#original)\n",[e]:"Evidence.\n"};
    const raw={...before,[b]:before[b]+"\n"+before[a]};
    check(raw[b].slice(0,before[b].length)===before[b]&&raw[b].slice(before[b].length+1)===before[a],"consolidate exact source blocks");
    const moves={[a]:b},provisionalAnchors={[a+"#original"]:b+"#original"};
    const prep=dependency({before,moves,anchors:provisionalAnchors});
    check(prep.status==="PREPARED","provisional dependency preparation");
    const work={...raw,[b]:(prep.edits[b]??before[b])+"\n"+(prep.edits[a]??before[a]),[c]:prep.edits[c],[x]:prep.edits[x]};
    delete work[a];
    check(!Object.hasOwn(work,a)&&Object.hasOwn(before,a),"working elimination without modifying frozen sources");
    check(work[b].match(/Same fact\./g).length===2,"no premature deduplication");
    check(work[c]==="[Old](keep/B.md#original)\n"&&work[x].includes("keep/B.md#original"),"immediate local and cross-repository inbound redirects");
    check(work[b].includes("[Evidence](../old/evidence.md)"),"moved relative link rebased");
    check(dependency({mode:"audit",before,after:work,moves,anchors:provisionalAnchors}).status==="SUPPORTED_REFERENCES_VERIFIED","working dependency audit");
    const d=decompile({files:before,targets:[a,b]});
    check(d.exactGroups.some(g=>g.length===2),"frozen source registry retains duplicate occurrences");
    const anchors={[a+"#original"]:b+"#combined-original"};
    const finalPrep=dependency({before,moves,anchors});
    const after={...work,[b]:"# Retained\n\nSame fact.\n\n## Combined original\n\n[Evidence](../old/evidence.md)\n",[c]:finalPrep.edits[c],[x]:finalPrep.edits[x]};
    check(!Object.hasOwn(after,a)&&after[b].match(/Same fact\./g).length===1,"deduplicate after working elimination");
    check(after[c].includes("#combined-original")&&after[x].includes("#combined-original"),"final anchor redirects");
    const audit=dependency({mode:"audit",before,after,moves,anchors});
    check(audit.status==="SUPPORTED_REFERENCES_VERIFIED","final independent dependency audit");
    const dispositions={};
    for(const u of d.units){
      if(u.kind==="separator"||after[b].includes(u.text))continue;
      const span={"# Original\n":"## Combined original\n","[Evidence](evidence.md)\n":"[Evidence](../old/evidence.md)\n"}[u.text];
      if(!span)throw Error("Unexpected fixture source unit");
      const start=after[b].indexOf(span);
      dispositions[u.id]={kind:"semantic",target:b,start,end:start+span.length,reviewed:true,rationale:"Fixture heading identity or rebased link; original content preserved."};
    }
    const input=withEvidence({before,after,decomposition:d,dependencyReport:audit,dispositions,retire:[a],allowedChanges:[b,c,x],scopeReview:{complete:true,evidence:"All five fixture sources and reference forms checked."},requireProvenance:true,sourceRevisions:{"o/r":"a".repeat(40),"o/other":"b".repeat(40)}});
    const result=verify(input);
    check(result.status==="READY_FOR_PUBLICATION","consolidate-first preservation clearance");
    check(verify({...input,publication:{revision:"c".repeat(40),baseDigest:result.beforeDigest,files:after},provenanceStorage:{reference:"fixture commit",text:JSON.stringify(result.provenance)}}).status==="PUBLISHED_SNAPSHOT_MATCHED","consolidate-first publication fixture");
  }
  { const p="o/r:notes.md",q="o/r:real.md",before={[p]:"[^note]: Justifiably favour a claim.\n[ref]: real.md\n[actual](real.md)\n",[q]:"Evidence."};
    const fresh=dependency({mode:"index",before});
    check(fresh.index.records[p].edges.length===2,"footnote prose excluded, actual reference definitions retained");
    const stale={...fresh.index,parserRevision:1};
    check(dependency({mode:"index",before,referenceIndex:stale}).indexStats.reused===0,"obsolete parser cache invalidated");
  }
  { const a="o/r:old/A.md",b="o/r:new/B.md",c="o/r:other/A.md",z="o/r:other/index.md";
    const before={[a]:"old",[b]:"new",[c]:"different",[z]:"[Other](A.md)"};
    const after={[b]:"new",[c]:"different",[z]:"[Other](A.md)"};const moves={[a]:b};
    check(dependency({mode:"audit",before,after,moves}).status==="SUPPORTED_REFERENCES_VERIFIED","same basename distinct resolved target");
    check(dependency({mode:"audit",before,after:{...after,[z]:"[Other](A.md)\n\`A.md\`"},moves}).status==="SUPPORTED_REFERENCES_VERIFIED","same basename local literal");
    check(dependency({mode:"audit",before,after:{...after,[z]:"[Other](A.md)\n\`old/A.md\`"},moves}).issues.some(i=>i.kind==="RETIRED_PATH_LITERAL_REVIEW"),"full retired path retained");
    const url="https://github.com/o/r/blob/dev/missing.md",candidate={...after,[z]:after[z]+"\n[New]("+url+")"};
    const open=dependency({mode:"audit",before,after:candidate,moves}),issue=open.issues.find(i=>i.kind==="NEW_UNSUPPORTED_REFERENCE");
    check(!!issue&&open.status==="OPEN","new unsupported GitHub reference blocks");
    const outside={...after,[z]:after[z]+"\n[External](https://github.com/outside/repo/blob/main/unknown.md)"};
    check(dependency({mode:"audit",before,after:outside,moves}).issues.some(i=>i.kind==="NEW_UNSUPPORTED_REFERENCE"),"new unadmitted external repository reference blocks");
    const http={...after,[z]:after[z]+"\n[External](https://example.com/unknown)"};
    check(dependency({mode:"audit",before,after:http,moves}).issues.some(i=>i.kind==="NEW_UNSUPPORTED_REFERENCE"),"new unsupported external URL blocks");
    const review={...issue,reviewed:true,rationale:"review",evidence:"independently checked ref and target"};
    check(dependency({mode:"audit",before,after:candidate,moves,unsupportedReviews:[review]}).status==="SUPPORTED_REFERENCES_VERIFIED","bound unsupported review");
    check(dependency({mode:"audit",before,after:{...candidate,[z]:candidate[z]+"\nchanged"},moves,unsupportedReviews:[review]}).status==="OPEN","stale unsupported review rejected");
    const refs={"o/r":"feature/topic"},branchBefore={...before,[z]:"[Old](https://github.com/o/r/blob/feature/topic/old/A.md)"};
    const prep=dependency({before:branchBefore,moves,repositoryRefs:refs});
    check(prep.edits[z]==="[Old](https://github.com/o/r/blob/feature/topic/new/B.md)","non-main ref rewrite");
    check(dependency({mode:"audit",before:branchBefore,after:{...after,[z]:prep.edits[z]},moves,repositoryRefs:refs}).status==="SUPPORTED_REFERENCES_VERIFIED","non-main audit");
    const idx=dependency({mode:"index",before:branchBefore,repositoryRefs:refs});
    check(dependency({mode:"index",before:branchBefore,referenceIndex:idx.index}).indexStats.reused===0,"ref change invalidates cached index");
  }
  return n;
}
console.log(tests(digest,snapshot,decompile,dependency,verify)+' assertions passed');
