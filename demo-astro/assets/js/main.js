(function(){
  var b=document.querySelector('.menu-toggle'),n=document.getElementById('nav');
  if(b&&n){b.addEventListener('click',function(){var o=n.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Chiudi':'Menu';});}
  var f=document.getElementById('contact-form');
  if(f){f.addEventListener('submit',function(e){e.preventDefault();
    if(!f.reportValidity())return;
    var d=new FormData(f),body='Nome: '+d.get('nome')+'\nTelefono: '+d.get('tel')+'\nMotivo: '+d.get('motivo')+'\n\n'+(d.get('msg')||'');
    location.href='mailto:info@onoranzelasindone.it?subject='+encodeURIComponent('Richiesta dal sito – '+d.get('motivo'))+'&body='+encodeURIComponent(body);
  });}
})();
