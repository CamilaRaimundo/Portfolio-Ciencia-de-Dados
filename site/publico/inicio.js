// Liga os componentes de pecas.js à página inicial.
{
  const FRASES = {
    suporte: "Bug, configuração ou infraestrutura? Separo os três antes de propor qualquer solução.",
    dados: "Já troquei mensagens de campanha porque os dados mandaram. O retorno aumentou.",
    codigo: "Comecei mantendo sistemas escritos por outras pessoas. Hoje trabalho com SQL, Java e JavaScript.",
    pessoas: "Explico para o cliente, para o time de produto e para quem entrou ontem. Cada um do seu jeito.",
    arquivo: "Comecei em cartório. Desde então, o que resolvo fica registrado."
  };
  const botoes = [...document.querySelectorAll("#areas button")], frase = document.getElementById("frase");
  const figura = Camila.pecas(document.getElementById("figura"), "suporte", { palco: true, cursor: true, fundo: "azul" });
  const marcar = (lista, b) => lista.forEach(x => x.setAttribute("aria-pressed", x === b));
  const ir = b => { marcar(botoes, b); figura.formar(b.dataset.f); frase.textContent = FRASES[b.dataset.f]; };
  // Passa uma vez por todas as áreas e para. Qualquer escolha da pessoa interrompe.
  let passo = 0, volta = 0;
  const parar = () => clearInterval(volta);
  botoes.forEach(b => b.onclick = () => { parar(); ir(b); });
  document.getElementById("areas").addEventListener("focusin", parar);
  if (!matchMedia("(prefers-reduced-motion: reduce)").matches) volta = setInterval(() => {
    if (document.hidden || scrollY > innerHeight * .7) return;
    passo++; ir(botoes[passo % botoes.length]); if (passo >= botoes.length) parar();
  }, 4600);

  document.querySelectorAll("canvas[data-fig]").forEach(c => Camila.pecas(c, c.dataset.fig));
  document.querySelectorAll("[data-telas]").forEach(a => {
    const img = a.querySelector(".tela"), bs = [...a.querySelectorAll("[data-src]")];
    bs.forEach(b => b.onclick = () => { marcar(bs, b); img.src = b.dataset.src; img.alt = b.dataset.alt; });
  });
  Camila.sinal(document.getElementById("sinal"));
  Camila.caso(document.getElementById("caso"));
}
