import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import vm from 'node:vm';
import ts from 'typescript';
const require=createRequire(import.meta.url);
const compiled=ts.transpileModule(readFileSync(new URL('../src/store/pplExamStore.ts',import.meta.url),'utf8'),{compilerOptions:{module:ts.ModuleKind.CommonJS}}).outputText;
function setup({saved=null,failAt=-1}={}) {
  let time=1000, storage=saved, calls=0;const requested=[];
  const questions=Array.from({length:12},(_,i)=>({id:`q${i}`,options:['faux','juste','autre','dernier'],options_en:['wrong','right','other','last']}));
  const context={exports:{},Date:{now:()=>time},sessionStorage:{getItem:()=>storage,setItem:(_,value)=>{storage=value;}},require:(name)=>{
    if(name==='zustand')return require('zustand');
    if(name==='@/api/client')return {apiClient:{get:async(url)=>{requested.push(url);return {data:{paper:{id:'human_performance',count:12,minutes:18},questions}};}}};
    if(name==='@/api/questions')return {questionsApi:{answer:async(id,letter)=>{
      calls++;if(calls===failAt)throw Error('offline');
      return {data:{correct:letter==='B',correct_answer:'juste',explanation_fr:'Correction',explanation_en:'Explanation'}};
    }}};
    throw Error(name);
  }};
  vm.runInNewContext(compiled,context);
  return {store:context.exports.usePPLExamStore,resultKey:context.exports.resultKey,lessonPath:context.exports.lessonPath,licenses:context.exports.EXAM_LICENSES,requested,calls:()=>calls,save:()=>storage,advance:(ms)=>{time+=ms;}};
}
test('no correction before submission; 9/12 passes and blanks receive zero',async()=>{
  const x=setup();await x.store.getState().start('human_performance');
  for(let i=0;i<9;i++)x.store.getState().choose(`q${i}`,'B');
  assert.equal(x.calls(),0);assert.equal(Object.keys(x.store.getState().results).length,0);
  await x.store.getState().finish();
  assert.equal(x.store.getState().completed.human_performance.correct,9);
  assert.equal(x.store.getState().completed.human_performance.passed,true);
  assert.equal(x.store.getState().results.q11.correct,false);
  x.store.getState().choose('q11','B');assert.equal(x.store.getState().answers.q11,undefined);
});
test('8/12 fails and another paper result cannot substitute for it',async()=>{
  const x=setup();await x.store.getState().start('human_performance');
  for(let i=0;i<8;i++)x.store.getState().choose(`q${i}`,'B');
  await x.store.getState().finish();assert.equal(x.store.getState().completed.human_performance.passed,false);
  assert.equal(Object.keys(x.store.getState().completed).length,1);
});
test('deadline survives reload and late choices are rejected',async()=>{
  const x=setup();await x.store.getState().start('human_performance');x.store.getState().choose('q0','A');
  const deadline=x.store.getState().deadline;
  const y=setup({saved:x.save()});assert.equal(y.store.getState().deadline,deadline);
  y.advance(18*60_000);y.store.getState().choose('q0','B');
  assert.equal(y.store.getState().answers.q0,'A');await y.store.getState().finish();
  assert.equal(y.store.getState().phase,'finished');
});
test('failed grading freezes choices and retry does not resubmit completed corrections',async()=>{
  const x=setup({failAt:3});await x.store.getState().start('human_performance');
  x.store.getState().choose('q0','B');await x.store.getState().finish();
  assert.equal(x.store.getState().phase,'grading');assert.equal(Object.keys(x.store.getState().results).length,2);
  x.store.getState().choose('q2','B');assert.equal(x.store.getState().answers.q2,undefined);
  const y=setup({saved:x.save()});await y.store.getState().finish();
  assert.equal(y.calls(),10);assert.equal(y.store.getState().phase,'finished');
});
test('a LAPL paper is requested and scored separately from the same PPL paper',async()=>{
  const x=setup();
  await x.store.getState().start('human_performance');
  for(let i=0;i<12;i++)x.store.getState().choose(`q${i}`,'B');
  await x.store.getState().finish();x.store.getState().close();
  x.store.getState().setLicense('LAPL');
  await x.store.getState().start('human_performance');
  x.store.getState().choose('q0','B');await x.store.getState().finish();
  assert.deepEqual([...x.requested],['/api/ppl/exam-papers/human_performance','/api/lapl/exam-papers/human_performance']);
  const {completed}=x.store.getState();
  assert.equal(completed[x.resultKey('PPL','human_performance')].passed,true);
  assert.equal(completed[x.resultKey('LAPL','human_performance')].passed,false);
  assert.equal(completed[x.resultKey('LAPL','human_performance')].correct,1);
});
test('the licence cannot change during a paper and survives a reload',async()=>{
  const x=setup();x.store.getState().setLicense('LAPL');await x.store.getState().start('human_performance');
  x.store.getState().setLicense('PPL');assert.equal(x.store.getState().license,'LAPL');
  const y=setup({saved:x.save()});assert.equal(y.store.getState().license,'LAPL');
  const old=JSON.parse(x.save());delete old.license;
  assert.equal(setup({saved:JSON.stringify(old)}).store.getState().license,'PPL');
});
test('every offered licence asks for its own papers and survives a reload; an unknown one falls back to PPL',async()=>{
  const {licenses}=setup();assert.ok(licenses.includes('PPL')&&licenses.includes('LAPL'));
  for(const license of licenses){
    const x=setup();x.store.getState().setLicense(license);await x.store.getState().start('062');
    assert.deepEqual([...x.requested],[`/api/${license.toLowerCase()}/exam-papers/062`]);
    assert.equal(setup({saved:x.save()}).store.getState().license,license);
    assert.equal(setup({saved:x.save().replaceAll(`"license":"${license}"`,'"license":"XYZ"')}).store.getState().license,'PPL');
  }
});
test('a corrected question leads to its own lesson, whatever the licence',()=>{
  const {lessonPath}=setup();
  assert.equal(lessonPath({license:'LAPL',category:'airlaw',lesson_id:'abc'}),'/lessons/LAPL/airlaw/abc');
  assert.equal(lessonPath({license:'PPL',category:'meteorology'}),null);
});
