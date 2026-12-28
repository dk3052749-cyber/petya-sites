// Мобильное меню
var burger = document.getElementById('burger');
var nav = document.getElementById('nav');
if (burger && nav) {
  burger.addEventListener('click', function () {
    var open = nav.classList.toggle('open');
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
  nav.addEventListener('click', function (e) {
    if (e.target.tagName === 'A') {
      nav.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
    }
  });
}

// Тень шапки при прокрутке
var header = document.getElementById('header');
window.addEventListener('scroll', function () {
  header.classList.toggle('scrolled', window.scrollY > 10);
}, { passive: true });

// Лайтбокс для фото работ
var lightbox = document.getElementById('lightbox');
var lightboxImg = document.getElementById('lightboxImg');
function closeLightbox() { lightbox.hidden = true; lightboxImg.src = ''; }
document.querySelectorAll('[data-lightbox]').forEach(function (btn) {
  btn.addEventListener('click', function () {
    lightboxImg.src = btn.getAttribute('data-lightbox');
    lightbox.hidden = false;
  });
});
document.getElementById('lightboxClose').addEventListener('click', closeLightbox);
lightbox.addEventListener('click', function (e) { if (e.target === lightbox) closeLightbox(); });
document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeLightbox(); });

// Появление блоков при прокрутке
var reveals = document.querySelectorAll('.reveal');
var reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
if (reveals.length && !reducedMotion && 'IntersectionObserver' in window) {
  document.body.classList.add('reveal-ready');
  var revealIO = new IntersectionObserver(function (entries) {
    entries.forEach(function (en) {
      if (en.isIntersecting) {
        var el = en.target;
        el.classList.add('inview');
        revealIO.unobserve(el);
        setTimeout(function () { el.classList.remove('reveal', 'inview'); }, 1050);
      }
    });
  }, { threshold: 0.12 });
  reveals.forEach(function (el) { revealIO.observe(el); });
}
