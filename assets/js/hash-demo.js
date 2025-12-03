// Demo interactiva de Tabla Hash (chaining y open addressing - linear probing)
(function(){
  // Simple función hash para strings
  function hashString(s){
    let h=0; for(let i=0;i<s.length;i++){h=(h*31 + s.charCodeAt(i))|0} return Math.abs(h);
  }

  class HashTable{
    constructor(capacity=8, mode='chaining'){
      this.capacity=capacity;
      this.mode=mode; // 'chaining' or 'open'
      this.reset();
    }
    reset(){
      if(this.mode==='chaining'){
        this.table=Array.from({length:this.capacity},()=>[]);
      } else {
        this.table=Array.from({length:this.capacity},()=>({state:'empty', key:null, value:null}));
      }
      this.log=[];
    }
    put(key,value){
      const idx = hashString(String(key)) % this.capacity;
      if(this.mode==='chaining'){
        const bucket=this.table[idx];
        const found=bucket.find(n=>n.key===key);
        if(found){ found.value=value; this.logPush(`Actualizar ${key} en índice ${idx}`); }
        else{ bucket.push({key,value}); this.logPush(`Insertar ${key}:${value} en índice ${idx} (bucket)`); }
      } else {
        for(let i=0;i<this.capacity;i++){
          const j=(idx+i)%this.capacity;
          const slot=this.table[j];
          if(slot.state==='empty' || slot.state==='deleted' || slot.key===key){
            this.table[j]={state:'used',key,value};
            this.logPush(`Insertar ${key}:${value} en índice ${j} (probe)`);
            return;
          }
        }
        this.logPush('Tabla llena — rehash necesaria');
      }
    }
    get(key){
      const idx = hashString(String(key)) % this.capacity;
      if(this.mode==='chaining'){
        const bucket=this.table[idx];
        const found=bucket.find(n=>n.key===key);
        this.logPush(found?`Encontrado ${key} -> ${found.value} en índice ${idx}`:`${key} no encontrado en índice ${idx}`);
        return found?found.value:null;
      } else {
        for(let i=0;i<this.capacity;i++){
          const j=(idx+i)%this.capacity;
          const slot=this.table[j];
          if(slot.state==='empty'){ this.logPush(`${key} no encontrado (celda vacía en ${j})`); return null }
          if(slot.state==='used' && slot.key===key){ this.logPush(`Encontrado ${key} -> ${slot.value} en índice ${j}`); return slot.value }
        }
        this.logPush(`${key} no encontrado tras buscar toda la tabla`);
        return null;
      }
    }
    delete(key){
      const idx = hashString(String(key)) % this.capacity;
      if(this.mode==='chaining'){
        const bucket=this.table[idx];
        const i=bucket.findIndex(n=>n.key===key);
        if(i>=0){ bucket.splice(i,1); this.logPush(`Eliminado ${key} del bucket índice ${idx}`); return true }
        this.logPush(`${key} no encontrado en bucket ${idx}`); return false
      } else {
        for(let i=0;i<this.capacity;i++){
          const j=(idx+i)%this.capacity;
          const slot=this.table[j];
          if(slot.state==='empty'){ this.logPush(`${key} no encontrado (celda vacía en ${j})`); return false }
          if(slot.state==='used' && slot.key===key){ this.table[j]={state:'deleted',key:null,value:null}; this.logPush(`Marcado tombstone en índice ${j} para ${key}`); return true }
        }
        this.logPush(`${key} no encontrado tras buscar toda la tabla`); return false
      }
    }
    logPush(msg){
      this.log.unshift(`${new Date().toLocaleTimeString()} — ${msg}`);
      if(this.log.length>50) this.log.pop();
    }
  }

  // Render y control DOM
  function createDemo(container){
    const capacityInput=document.createElement('input'); capacityInput.type='number'; capacityInput.value=8; capacityInput.min=2; capacityInput.style.width='80px';
    const modeSelect=document.createElement('select'); ['chaining','open'].forEach(m=>{const o=document.createElement('option');o.value=m;o.textContent=m;modeSelect.appendChild(o)});
    const keyInput=document.createElement('input'); keyInput.placeholder='clave';
    const valueInput=document.createElement('input'); valueInput.placeholder='valor';
    const insertBtn=document.createElement('button'); insertBtn.textContent='Insertar';
    const getBtn=document.createElement('button'); getBtn.textContent='Buscar';
    const delBtn=document.createElement('button'); delBtn.textContent='Eliminar';
    const resetBtn=document.createElement('button'); resetBtn.textContent='Reset';

    const controls=document.createElement('div'); controls.className='hash-controls';
    controls.appendChild(capacityInput); controls.appendChild(modeSelect); controls.appendChild(keyInput); controls.appendChild(valueInput);
    controls.appendChild(insertBtn); controls.appendChild(getBtn); controls.appendChild(delBtn); controls.appendChild(resetBtn);

    const visual=document.createElement('div'); visual.className='hash-visual';
    const logEl=document.createElement('div'); logEl.className='log';

    const demoBox=document.createElement('div'); demoBox.className='hash-demo';
    demoBox.appendChild(controls); demoBox.appendChild(visual); demoBox.appendChild(logEl);
    container.appendChild(demoBox);

    let table=new HashTable(parseInt(capacityInput.value,10), modeSelect.value);

    function render(){
      visual.innerHTML='';
      if(table.mode==='chaining'){
        for(let i=0;i<table.capacity;i++){
          const b=document.createElement('div'); b.className='bucket';
          b.innerHTML=`<strong>Idx ${i}</strong>`;
          const arr=table.table[i];
          if(arr.length===0){ const s=document.createElement('div'); s.className='slot empty'; s.textContent='vacío'; b.appendChild(s)}
          else arr.forEach(n=>{ const s=document.createElement('div'); s.className='slot'; s.textContent=`${n.key}:${n.value}`; b.appendChild(s) })
          visual.appendChild(b);
        }
      } else {
        for(let i=0;i<table.capacity;i++){
          const b=document.createElement('div'); b.className='bucket'; b.innerHTML=`<strong>Idx ${i}</strong>`;
          const s=document.createElement('div'); s.className='slot';
          const slot=table.table[i];
          if(slot.state==='empty'){ s.classList.add('empty'); s.textContent='vacío' }
          else if(slot.state==='deleted'){ s.classList.add('tombstone'); s.textContent='tombstone' }
          else { s.textContent=`${slot.key}:${slot.value}` }
          b.appendChild(s); visual.appendChild(b);
        }
      }
      logEl.innerHTML = table.log.map(l=>`<div>${l}</div>`).join('');
    }

    insertBtn.addEventListener('click',()=>{
      const k=keyInput.value.trim(); const v=valueInput.value.trim(); if(!k){ alert('Introduce una clave'); return }
      table.put(k,v); render();
    });
    getBtn.addEventListener('click',()=>{ const k=keyInput.value.trim(); if(!k){ alert('Introduce una clave'); return } const r=table.get(k); render(); if(r!==null) alert(`Encontrado: ${r}`); });
    delBtn.addEventListener('click',()=>{ const k=keyInput.value.trim(); if(!k){ alert('Introduce una clave'); return } table.delete(k); render(); });
    resetBtn.addEventListener('click',()=>{ table=new HashTable(parseInt(capacityInput.value,10), modeSelect.value); render(); });

    modeSelect.addEventListener('change',()=>{ table=new HashTable(parseInt(capacityInput.value,10), modeSelect.value); render(); });
    capacityInput.addEventListener('change',()=>{ const c=parseInt(capacityInput.value,10)||8; table=new HashTable(c, modeSelect.value); render(); });

    render();
  }

  // Inicializar donde exista el contenedor
  document.addEventListener('DOMContentLoaded',()=>{
    const host=document.getElementById('hash-demo-host'); if(host) createDemo(host);
  });

})();
