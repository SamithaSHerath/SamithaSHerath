// Mark the active navigation section as the visitor scrolls.
if ('IntersectionObserver' in window) {
  const nav = [...document.querySelectorAll('nav a')];
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) if (entry.isIntersecting) {
      for (const a of nav) {
        if (a.hash === '#' + entry.target.id) a.setAttribute('aria-current', 'location');
        else a.removeAttribute('aria-current');
      }
    }
  }, {rootMargin: '-20% 0px -55% 0px'});
  nav.forEach(a => {const section=document.querySelector(a.hash);if(section)observer.observe(section);});
}
