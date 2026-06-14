// Replace any broken images with a neutral placeholder
document.addEventListener('DOMContentLoaded', ()=>{
  const placeholder = 'https://images.unsplash.com/photo-1520975922284-35ee4ee42174?w=1200&auto=format&fit=crop&q=60';
  document.querySelectorAll('img').forEach(img=>{
    img.addEventListener('error', ()=>{
      if(!img.dataset.fallback){
        img.dataset.fallback = '1';
        img.src = placeholder;
      }
    });
  });
});
