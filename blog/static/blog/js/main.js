/* DevInsight Blog - Main JavaScript */
document.addEventListener('DOMContentLoaded', function() {

  /* ── Mobile Hamburger Menu ── */
  const hamburger = document.querySelector('.hamburger');
  const navLinks = document.querySelector('.nav-links');
  if (hamburger && navLinks) {
    hamburger.addEventListener('click', function() {
      navLinks.classList.toggle('active');
      const spans = hamburger.querySelectorAll('span');
      hamburger.classList.toggle('open');
    });
  }

  /* ── Scroll Fade-In Animations ── */
  const fadeEls = document.querySelectorAll('.fade-in');
  if (fadeEls.length > 0) {
    const observer = new IntersectionObserver(function(entries) {
      entries.forEach(function(entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });
    fadeEls.forEach(function(el) { observer.observe(el); });
  }

  /* ── Newsletter AJAX Submission ── */
  const nlForm = document.getElementById('newsletter-form');
  if (nlForm) {
    nlForm.addEventListener('submit', function(e) {
      e.preventDefault();
      const formData = new FormData(nlForm);
      const msgEl = document.getElementById('newsletter-msg');
      fetch(nlForm.action, {
        method: 'POST',
        body: formData,
        headers: { 'X-Requested-With': 'XMLHttpRequest' }
      })
      .then(r => r.json())
      .then(data => {
        if (msgEl) {
          msgEl.textContent = data.message;
          msgEl.className = 'newsletter-msg ' + (data.success ? 'success' : 'error');
        }
        if (data.success) nlForm.reset();
      })
      .catch(() => {
        if (msgEl) {
          msgEl.textContent = 'Something went wrong. Please try again.';
          msgEl.className = 'newsletter-msg error';
        }
      });
    });
  }

  /* ── Reading Progress Bar ── */
  const progressBar = document.querySelector('.reading-progress');
  if (progressBar) {
    window.addEventListener('scroll', function() {
      const scrollTop = window.scrollY;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const progress = docHeight > 0 ? (scrollTop / docHeight) * 100 : 0;
      progressBar.style.width = progress + '%';
    });
  }

  /* ── Auto-dismiss Messages ── */
  const messages = document.querySelectorAll('.messages li');
  messages.forEach(function(msg) {
    setTimeout(function() {
      msg.style.opacity = '0';
      msg.style.transform = 'translateX(100%)';
      setTimeout(function() { msg.remove(); }, 300);
    }, 4000);
  });

  /* ── Smooth Scroll for Anchor Links ── */
  document.querySelectorAll('a[href^="#"]').forEach(function(anchor) {
    anchor.addEventListener('click', function(e) {
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        e.preventDefault();
        target.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    });
  });
});
