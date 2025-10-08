document.addEventListener('DOMContentLoaded', function(){
  // Stagger animate menu items
  const items = document.querySelectorAll('.menu-list li');
  items.forEach((el, i)=>{
    el.style.setProperty('--delay', (i * 0.08) + 's');
    el.classList.add('stagger-animate');
    el.setAttribute('data-delay', (i * 0.08).toString());
  });

  // Simple click pulse for buttons
  document.body.addEventListener('click', function(e){
    const t = e.target;
    if(t.matches('button, .button')){
      t.animate([
        { transform: 'scale(1)', opacity:1 },
        { transform: 'scale(0.97)', opacity:0.9 },
        { transform: 'scale(1)', opacity:1 }
      ], { duration: 250, easing: 'ease-out' });
    }
  });
});
