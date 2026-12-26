// Figuras de blocos, demonstração do sinal e caso para resolver.
window.Camila = (() => {
  // Cada letra é uma peça: b azul, p roxo, a água (só detalhe), w clara, k tinta, c céu.
  const FIGURAS = {
    suporte: ["....bbbbb....", "..bbbbbbbbb..", ".bbb.....bbb.", ".bb.......bb.", "bb.........bb", "ppp.......ppp", "ppp.......ppp", "ppp.......ppp", "ppp.......ppp", ".p.........b.", "..........bb.", "......aabbb.."],
    dados: ["............aaa", "............ppp", "............ppp", "....www.....ppp", "....www.....ppp", "....www.bbb.ppp", "....www.bbb.ppp", "bbb.www.bbb.ppp", "bbb.www.bbb.ppp", "bbb.www.bbb.ppp"],
    codigo: ["...b......ww..b...", "..bb......ww..bb..", ".bb......ww....bb.", "bb.......ww.....bb", "b.......ww.......b", "bb......ww......bb", ".bb....aa......bb.", "..bb...ww.....bb..", "...b..ww......b..."],
    pessoas: ["......ww......", "......ww......", ".ww..pppp..ww.", ".ww..pppp..ww.", "bbbb.paap.bbbb", "bbbb.pppp.bbbb", "bbbb..pp..bbbb", ".bb...pp...bb.", ".bb...pp...bb."],
    arquivo: [".....wwwwwww.", ".....wwwwwww.", "pppppwwwwwww.", "bbbbbbbbbbbbb", "bbbbbbbbbbbbb", "bbbbbaaabbbbb", "bbbbbbbbbbbbb", "bbbbbbbbbbbbb", "bbbbbbbbbbbbb"],
    cadeado: ["...wwwww...", "..ww...ww..", "..w.....w..", "..w.....w..", "bbbbbbbbbbb", "bbbbbbbbbbb", "bbbbaaabbbb", "bbbbbabbbbb", "bbbbbabbbbb", "bbbbbbbbbbb"]
  };
  const NOMES = { b: ["azul-luz", "azul", "azul-sombra"], p: ["roxo-luz", "roxo", "roxo-sombra"], a: ["agua-luz", "agua", "agua-sombra"], w: ["papel", "nevoa", "nevoa-sombra"], k: ["tinta-luz", "tinta", "tinta-sombra"], c: ["ceu-luz", "ceu", "ceu-sombra"] };
  // Sobre o campo azul as peças trocam de tom para não sumir.
  const NO_AZUL = { b: "w", p: "k", w: "c" };
  const EX = [.95, .15], EY = [-.42, .3], FUNDO = 2;

  function montar(nome, mapa) {
    const m = FIGURAS[nome], off = (18 - m[0].length) / 2, out = [];
    m.forEach((lin, r) => [...lin].forEach((c, x) => {
      if (c !== ".") for (let y = 0; y < FUNDO; y++) out.push({ x: x + off, y, z: m.length - 1 - r, c: mapa[c] || c, s: 1 });
    }));
    return out.sort((a, b) => a.x - b.x || a.z - b.z);
  }
  const px = (x, y, z) => [x * EX[0] + y * EY[0], x * EX[1] + y * EY[1] - z];

  function pecas(canvas, inicial, op = {}) {
    const mapa = op.fundo === "azul" ? NO_AZUL : {}, est = getComputedStyle(document.documentElement), cor = {};
    for (const k in NOMES) cor[k] = NOMES[k].map(n => est.getPropertyValue("--" + n).trim() || "#888");
    const g = canvas.getContext("2d"), calmo = matchMedia("(prefers-reduced-motion: reduce)");
    let atual = inicial, de = null, para = montar(inicial, mapa), t0 = 0, quadro = 0, mouse = null, W = 0, H = 0;
    const DUR = 620, ATRASO = 520;

    function caixa(ps) {
      let a = 1e9, b = 1e9, c = -1e9, d = -1e9;
      for (const p of ps) for (const [i, j, k] of [[0, 0, 1], [1, 0, 0], [0, 1, 0], [1, 1, 0], [1, 0, 1], [0, 1, 1]]) {
        const [u, v] = px(p.x + i, p.y + j, p.z + k); a = Math.min(a, u); b = Math.min(b, v); c = Math.max(c, u); d = Math.max(d, v);
      }
      return [a, b, c, d];
    }
    // No palco todas as figuras usam a mesma caixa, para o chão não pular.
    const FIXA = op.palco ? [-.9, -12, 17.3, 3.4] : null;

    function pintar(agora) {
      const n = Math.max(para.length, de ? de.length : 0), lista = [], andando = de && agora - t0 < DUR + ATRASO;
      for (let i = 0; i < n; i++) {
        const b = para[i] || { ...para[i % para.length], s: 0 };
        let p = b;
        if (andando) {
          const a = de[i] || { ...de[i % de.length], s: 0 };
          let k = Math.min(1, Math.max(0, (agora - t0 - (i / n) * ATRASO) / DUR));
          k = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
          p = { x: a.x + (b.x - a.x) * k, y: a.y + (b.y - a.y) * k + Math.sin(k * Math.PI) * 2.4, z: a.z + (b.z - a.z) * k + Math.sin(k * Math.PI) * 1.2, s: a.s + (b.s - a.s) * k, c: k < .5 ? a.c : b.c };
        }
        if (p.s > .02) lista.push(p);
      }
      if (!andando) de = null;
      const [a, b, c, d] = FIXA || caixa(para), e = Math.min(W / (c - a), H / (d - b)) * .98;
      const ox = (W - (c - a) * e) / 2 - a * e, oy = (H - (d - b) * e) / 2 - b * e;
      g.clearRect(0, 0, W, H);
      const pts = lista.map(p => {
        let y = p.y;
        if (mouse) { // a peça perto do cursor avança
          const [u, v] = px(p.x + .5, p.y + 1, p.z + .5), dist = Math.hypot(u * e + ox - mouse[0], v * e + oy - mouse[1]) / e;
          if (dist < 2.6) y += (1 - dist / 2.6) * 1.5;
        }
        return { ...p, y };
      }).sort((p, q) => (p.x + p.y * 1.6 + p.z) - (q.x + q.y * 1.6 + q.z));
      for (const p of pts) {
        const f = (1 - p.s) / 2, x0 = p.x + f, x1 = p.x + 1 - f, y0 = p.y + f, y1 = p.y + 1 - f, z0 = p.z + f, z1 = p.z + 1 - f, t = cor[p.c];
        face([[x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]], t[0]);
        face([[x0, y1, z0], [x1, y1, z0], [x1, y1, z1], [x0, y1, z1]], t[1]);
        face([[x1, y0, z0], [x1, y1, z0], [x1, y1, z1], [x1, y0, z1]], t[2]);
      }
      function face(q, cc) {
        g.beginPath();
        q.forEach((v, i) => { const [u, w] = px(...v); i ? g.lineTo(u * e + ox, w * e + oy) : g.moveTo(u * e + ox, w * e + oy); });
        g.closePath(); g.fillStyle = cc; g.fill(); g.strokeStyle = cc; g.lineWidth = .7; g.stroke();
      }
      quadro = 0;
      if (de) pedir();
    }
    function pedir() { if (!quadro) quadro = requestAnimationFrame(pintar); }
    function medir() {
      const r = Math.min(2, devicePixelRatio || 1); W = canvas.clientWidth; H = canvas.clientHeight;
      if (!W) return; canvas.width = W * r; canvas.height = H * r; g.setTransform(r, 0, 0, r, 0, 0); pintar(performance.now());
    }
    const obs = new ResizeObserver(medir); obs.observe(canvas); medir();
    if (op.cursor && matchMedia("(hover: hover)").matches && !calmo.matches) {
      canvas.addEventListener("pointermove", ev => { mouse = [ev.offsetX, ev.offsetY]; pedir(); });
      canvas.addEventListener("pointerleave", () => { mouse = null; pedir(); });
    }
    return {
      get atual() { return atual; },
      formar(nome) {
        if (nome === atual || !FIGURAS[nome]) return;
        atual = nome; de = calmo.matches ? null : para; para = montar(nome, mapa); t0 = performance.now(); pedir();
      }
    };
  }

  function sinal(raiz) {
    const $ = s => raiz.querySelector(s), apar = $(".aparelho .fila"), serv = $(".servidor .fila"), bt = $("[data-sinal]"), msg = $("[data-msg]");
    let ligado = false, fora = 3, dentro = 4, relogio = 0;
    const blocos = (el, n) => { while (el.children.length < n) el.append(document.createElement("i")); while (el.children.length > n) el.lastChild.remove(); };
    function ver() {
      blocos(apar, fora); blocos(serv, dentro);
      bt.textContent = ligado ? "Derrubar o sinal" : "Voltar o sinal"; bt.setAttribute("aria-pressed", ligado);
      msg.textContent = !ligado ? "Sem sinal. " + (fora === 1 ? "1 visita guardada" : fora + " visitas guardadas") + " no aparelho." : fora ? "Sinal de volta. Enviando o que ficou guardado." : "Tudo sincronizado: " + dentro + " visitas no servidor.";
    }
    function enviar() { clearTimeout(relogio); if (ligado && fora) relogio = setTimeout(() => { fora--; dentro++; ver(); enviar(); }, 380); }
    bt.onclick = () => { ligado = !ligado; ver(); enviar(); };
    $("[data-visita]").onclick = () => { if (fora + dentro >= 24) { fora = 0; dentro = 0; } fora++; ver(); enviar(); };
    ver();
  }
  function caso(raiz) {
    const bs = [...raiz.querySelectorAll("[data-r]")], alvo = raiz.querySelector("[data-resposta]");
    bs.forEach(b => b.onclick = () => { bs.forEach(x => x.setAttribute("aria-pressed", x === b)); alvo.textContent = b.dataset.r; });
  }
  return { pecas, sinal, caso, figuras: Object.keys(FIGURAS) };
})();
