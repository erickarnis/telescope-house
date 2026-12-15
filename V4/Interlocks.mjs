// Behavioural simulation only. No connection to an actuator or sensors.
export const rest='UNVERIFIED';
const closed=['CLOSED','INHIBITED'];
const moving=['OPENING','CLOSING','RETURNING'];
const losses=['MAINS_LOST','DRIVE_FAILED','WATCHDOG_TRIP'];
const unsafe=['PRECIPITATION','ICE','WIND','LINK_LOST','LOW_RESERVE','SENSOR_STALE','DAYLIGHT','TOO_COLD','LEVEL_DRIFT'];
export function step(s,e){
 if(s==='FAULT')return s;
 if(['OBSTRUCTION','LIMIT_CONFLICT','TIMEOUT','LINE_SLACK'].includes(e))return 'FAULT';
 if(s==='UNVERIFIED'){
  if(e==='ALL_CLOSED')return 'INHIBITED';
  if(e==='EXPOSED_PATH_CLEAR')return 'RETURNING';
  return s;
 }
 if(closed.includes(s)){
  if(unsafe.includes(e)||losses.includes(e))return 'INHIBITED';
  if(e==='ALL_CHECKS_PASS')return 'CLOSED';
  if(s==='CLOSED'&&e==='SESSION_REQUEST')return 'OPENING';
  return s;
 }
 if(e==='ALL_CLOSED'&&['RETURNING','CLOSING'].includes(s))return 'INHIBITED';
 if(losses.includes(e))return 'RETURNING';
 if(s==='OPENING'&&e==='ALL_OPEN')return 'OBSERVING';
 if(['OBSERVING','OPENING'].includes(s)&&(unsafe.includes(e)||e==='SESSION_END'))return 'CLOSING';
 return s;
}
export function tests(){
 const assert=(ok,what)=>{if(!ok)throw Error(what)};
 const apply=(...events)=>events.reduce(step,rest);
 const start=['ALL_CLOSED','ALL_CHECKS_PASS','SESSION_REQUEST'];
 assert(apply('SESSION_REQUEST')===rest,'unknown cannot open');
 assert(apply('ALL_CLOSED','SESSION_REQUEST')==='INHIBITED','no health check');
 assert(apply('EXPOSED_PATH_CLEAR','ALL_CLOSED')==='INHIBITED','boot recovery');
 assert(apply(...start,'ALL_OPEN','SESSION_END','ALL_CLOSED','ALL_CHECKS_PASS')==='CLOSED','normal session');
 for(let e of [...unsafe,...losses]){
  assert(apply('ALL_CLOSED','ALL_CHECKS_PASS',e,'SESSION_REQUEST')==='INHIBITED',e);
  for(let state of ['OPENING','OBSERVING']){
   const t=step(state,e);
   assert(t===(losses.includes(e)?'RETURNING':'CLOSING'),e);
   assert(step(t,'SESSION_REQUEST')===t,'do not reverse');
   assert(step(t,'ALL_CLOSED')==='INHIBITED','no restart');
  }
 }
 for(let s of moving)for(let e of ['OBSTRUCTION','LIMIT_CONFLICT','TIMEOUT','LINE_SLACK']){
  assert(step(step(s,e),'ALL_CHECKS_PASS')==='FAULT','latch');
 }
 assert(step('CLOSING','MAINS_LOST')==='RETURNING','power fail during closure');
 return 'Passed boot, normal cycle, 13 inhibit and closure events, cold, ice, obstruction and fault latch tests';
}
