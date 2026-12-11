const bookKey='apex-coinbase-book-v1';
async function updateBook(bars){
 const log=JSON.parse(localStorage.getItem(bookKey)||'[]');
 for(const x of log){
  if(x.actual==null && bars.has(x.start)) x.actual=sign(bars.get(x.start));
 }
 localStorage.setItem(bookKey,JSON.stringify(log));
 const done=log.filter(x=>x.signal && x.actual!=null);
 el('bookRecord').textContent='Forward: '+done.filter(x=>x.actual===x.signal).length+'/'+done.length+' correct. Always up: '+done.filter(x=>x.actual>0).length+'/'+done.length+'.';
 let now=Math.floor(Date.now()/1000);
 const start=now-now%step+step;
 let x=log.find(row=>row.start===start);
 if(!x){
  const resp=await fetch('https://api.exchange.coinbase.com/products/BTC-USD/book?level=1',{cache:'no-store',signal:AbortSignal.timeout(10000)});
  if(!resp.ok) throw Error('Book HTTP '+resp.status);
  const q=await resp.json();
  now=Math.floor(Date.now()/1000);
  const bid=q.bids?.[0]?.slice(0,2).map(Number),ask=q.asks?.[0]?.slice(0,2).map(Number);
  const quoted=Date.parse(q.time)/1000;
  if(!bid||!ask||![...bid,...ask].every(v=>Number.isFinite(v)&&v>0)||bid[0]>=ask[0]||!Number.isFinite(quoted)||Math.abs(now-quoted)>15||now>=start) throw Error('Waiting for a fresh exchange quote');
  x={start,made:now,time:q.time,sequence:q.sequence,bid,ask,signal:Math.sign(bid[1]-ask[1])};
  log.push(x);localStorage.setItem(bookKey,JSON.stringify(log));
 }
 el('bookCall').textContent=(x.signal?label(x.signal):'ABSTAIN')+' · '+utc(start)+' to '+utc(start+step);
 el('bookQuote').textContent='Snapshot '+x.time+' · best bid '+x.bid[1]+' BTC at $'+x.bid[0]+' · best ask '+x.ask[1]+' BTC at $'+x.ask[0]+'.';
}