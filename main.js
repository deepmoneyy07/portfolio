(() => {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Rotating hero words
  const words = ['stops the scroll.', 'tells a story.', 'gets shared.', 'ships on time.', 'is made with AI.'];
  const rot = document.querySelector('.rotator');
  let i = 0;
  if (rot && !reduce) setInterval(() => {
    i = (i + 1) % words.length;
    rot.innerHTML = `<span class="word">${words[i]}</span>`;
  }, 2400);

  // Reveal on scroll + count-up numbers
  const countUp = el => {
    const end = +el.dataset.count, pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
    if (reduce) { el.textContent = pre + end + suf; return; }
    const t0 = performance.now(), dur = 1400;
    const step = t => {
      const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + Math.round(end * e) + suf;
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver(entries => entries.forEach(en => {
    if (!en.isIntersecting) return;
    en.target.classList.add('in');
    en.target.querySelectorAll('[data-count]').forEach(countUp);
    io.unobserve(en.target);
  }), { threshold: 0.15 });
  document.querySelectorAll('.reveal').forEach((el, n) => {
    el.style.transitionDelay = (n % 4) * 80 + 'ms';
    io.observe(el);
  });

  // Videos: load when near the viewport, play while visible
  const vio = new IntersectionObserver(entries => entries.forEach(en => {
    const v = en.target;
    if (en.isIntersecting) {
      if (!v.src) v.src = v.dataset.src;
      if (!reduce) v.play().catch(() => {});
    } else v.pause();
  }), { threshold: 0.35 });
  document.querySelectorAll('video[data-src]').forEach(v => vio.observe(v));

  // 3D tilt on cards
  if (!reduce && matchMedia('(hover:hover)').matches) {
    document.querySelectorAll('.tilt').forEach(card => {
      card.addEventListener('mousemove', e => {
        const r = card.getBoundingClientRect();
        const x = (e.clientX - r.left) / r.width - .5, y = (e.clientY - r.top) / r.height - .5;
        card.style.transform = `perspective(900px) rotateY(${x * 8}deg) rotateX(${-y * 8}deg) translateY(-6px)`;
      });
      card.addEventListener('mouseleave', () => card.style.transform = '');
    });
    const blob = document.querySelector('.cursor-blob');
    addEventListener('mousemove', e => { blob.style.left = e.clientX + 'px'; blob.style.top = e.clientY + 'px'; });
  }

  // LinkedIn embeds load on click (keeps the page fast and avoids third-party loads until asked)
  document.querySelectorAll('.embed').forEach(box => {
    box.querySelector('button').addEventListener('click', () => {
      box.innerHTML = `<iframe src="https://www.linkedin.com/embed/feed/update/urn:li:activity:${box.dataset.embed}" title="LinkedIn post" loading="lazy" allowfullscreen></iframe>`;
    });
  });
})();
