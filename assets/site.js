// Mobile nav toggle — shared across all pages.
document.addEventListener('click', function (e) {
  var btn = e.target.closest('.menu-btn');
  if (btn) {
    document.querySelector('.nav .links').classList.toggle('open');
  } else if (!e.target.closest('.nav .links')) {
    var links = document.querySelector('.nav .links.open');
    if (links) links.classList.remove('open');
  }
});
