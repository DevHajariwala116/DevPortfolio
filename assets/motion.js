(() => {
  if (window.portfolioMotion) return;
  window.portfolioMotion = true;
  const {sin, cos, PI} = Math;
  const tau = 2 * PI;
  const motion = matchMedia("(prefers-reduced-motion: reduce)");
  const rings = [];
  // A trefoil with a local coordinate frame perpendicular to its tangent.
  for (let i = 0; i < 360; i++) {
    const t = tau * i / 360;
    const x = sin(t) + 2*sin(2*t), y = cos(t) - 2*cos(2*t), z = -sin(3*t);
    const a = cos(t)+4*cos(2*t), b = -sin(t)+4*sin(2*t), c = -3*cos(3*t);
    const length = Math.hypot(a,b,c), planar = Math.hypot(a,b);
    const points = [];
    for (let j = 0; j < 80; j++) {
      const u = tau*j/80 + t*2;
      const r = .68 + .07*cos(5*u-6*t);
      const m = r*cos(u)/planar, n = r*sin(u)/length;
      points.push([x-b*m-a*c*n/planar, y+a*m-b*c*n/planar, z+planar*n]);
    }
    rings.push(points);
  }
  const dust = Array.from({length:340}, () =>
    [Math.random()*8-4, Math.random()*8-4, Math.random()*tau]);
  let canvas, ctx, visible = false, frame, last = 0;
  let mx = 0, my = 0, dx = 0, dy = 0;
  addEventListener("pointermove", e => {
    mx = e.clientX/innerWidth-.5;
    my = e.clientY/innerHeight-.5;
  });
  function draw(now) {
    if (!visible || !canvas?.isConnected || !ctx) return;
    if (!motion.matches) {
      frame = requestAnimationFrame(draw);
      if (now-last < 30) return;
    }
    last = now;
    const t = motion.matches ? 0 : now*.001;
    dx += (mx-dx)*.06;
    dy += (my-dy)*.06;
    const portrait = canvas.nextElementSibling;
    if (portrait) {
      portrait.style.transform = motion.matches ? "none" :
        "perspective(900px) rotateX("+(-dy*15)+"deg) rotateY("+(dx*20)+"deg)";
    }
    const angle = .36 + .49*sin(t*.55) + (t ? dx*.85 : 0);
    const tilt = .24*cos(t*.42) + (t ? dy*.85 : 0);
    const roll = t*.15-.24;
    const A=cos(angle), B=sin(angle), C=cos(tilt), D=sin(tilt), E=cos(roll), F=sin(roll);
    const size = canvas.width, scale = size/8.2;
    ctx.setTransform(scale,0,0,scale,size/2,size/2);
    ctx.clearRect(-5,-5,10,10);
    ctx.globalCompositeOperation = "lighter";
    ctx.fillStyle = "#a9baff";
    for (const [x,y,p] of dust) {
      ctx.globalAlpha = .32+.27*sin(t+p);
      ctx.fillRect(x+.18*cos(t*.3+p), y+.18*sin(t*.3+p), .018,.018);
    }
    const stride = size < 700 ? 2 : 1;
    for (let i=0; i<rings.length; i+=stride) {
      const phase = i*tau/360;
      const wave = cos(phase*3-t*1.6);
      ctx.fillStyle = "hsl("+(237+49*sin(phase*2+t*.34))+" 100% "+(66+10*wave)+"%)";
      for (const [x,y,z] of rings[i]) {
        const h = x*A+z*B, k = z*A-x*B, v = y*C-k*D, depth = k*C+y*D;
        const s = 1+depth*.036;
        const dot = (.021+.004*depth+.004*wave)*Math.sqrt(stride);
        ctx.globalAlpha = .49+.105*depth+.13*wave;
        ctx.fillRect((h*E-v*F)*s,(v*E+h*F)*s,dot,dot);
      }
    }
  }
  function restart() {
    cancelAnimationFrame(frame);
    frame = requestAnimationFrame(draw);
  }
  const visibility = new IntersectionObserver(([entry]) => {
    visible = entry.isIntersecting;
    restart();
  });
  const resize = new ResizeObserver(() => {
    canvas.width = canvas.height = Math.min(1500,canvas.clientWidth*Math.min(devicePixelRatio,2));
    restart();
  });
  motion.addEventListener("change",restart);
  const short = matchMedia("(max-height: 580px)");
  let slots = [], deckFrame = 0;
  const clamp = value => Math.max(0, Math.min(1, value));
  function drawDeck() {
    deckFrame = 0;
    if (!slots.length) return;
    const rects = slots.map(slot => slot.getBoundingClientRect());
    const still = motion.matches || short.matches;
    slots.forEach((slot, i) => {
      const rect = rects[i];
      const next = slot.nextElementSibling ? rects[i + 1] : null;
      const lift = still ? 0 : clamp((rect.top - innerHeight * .64) / (innerHeight * .36));
      const depth = still || !next ? 0 : clamp(1 - (next.top - rect.top) / rect.height);
      const side = i % 2 ? 1 : -1;
      const style = slot.firstElementChild.style;
      style.setProperty("--enter-x", side * lift * 12 + "%");
      style.setProperty("--turn", side * lift * 7 + "deg");
      style.setProperty("--depth", depth.toFixed(3));
    });
  }
  function scheduleDeck() {
    if (slots.length && !deckFrame) deckFrame = requestAnimationFrame(drawDeck);
  }
  addEventListener("scroll", scheduleDeck, {passive:true});
  addEventListener("resize", scheduleDeck);
  motion.addEventListener("change",scheduleDeck);
  const cardSize = new ResizeObserver(entries => {
    for (const {target, contentRect} of entries) {
      target.style.setProperty("--card-height", contentRect.height + "px");
    }
    scheduleDeck();
  });
  let activePanel;
  const skillReveal = new IntersectionObserver(entries => {
    for (const {target, isIntersecting} of entries) {
      if (!isIntersecting || motion.matches) continue;
      const tiles = Array.from(target.querySelectorAll(".tech-tile"));
      const cx = target.clientWidth / 2, cy = target.clientHeight / 2;
      for (const tile of tiles) {
        const x = cx - tile.offsetLeft - tile.offsetWidth / 2;
        const y = cy - tile.offsetTop - tile.offsetHeight / 2;
        const delay = Math.min(240, Math.hypot(x, y) * .48);
        tile.animate([
          {transform: "translate("+x+"px,"+y+"px) scale(.18)", opacity: 0},
          {transform: "translate("+(-x*.028)+"px,"+(-y*.028)+"px) scale(1.02)", opacity: 1, offset: .78},
          {transform: "none", opacity: 1}
        ], {duration: 660, delay, easing: "cubic-bezier(.2,.72,.22,1)", fill: "backwards"});
      }
    }
  }, {threshold: .1});
  function mount() {
    const panel = document.querySelector('.tech-grid[data-state="active"]');
    if (activePanel !== panel) {
      skillReveal.disconnect();
      activePanel = panel;
      if (panel) skillReveal.observe(panel);
    }
    const next = document.getElementById("particle-knot");
    if (canvas === next) return;
    visibility.disconnect();
    resize.disconnect();
    canvas = next;
    slots = Array.from(document.querySelectorAll(".deck-slot"));
    cardSize.disconnect();
    slots.forEach(slot => cardSize.observe(slot));
    scheduleDeck();
    if (!canvas) return;
    ctx = canvas.getContext("2d");
    visibility.observe(canvas);
    resize.observe(canvas);
  }
  new MutationObserver(mount).observe(document.body,{childList:true,subtree:true,attributeFilter:["data-state"]});
  mount();
})();
