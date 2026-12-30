import base64
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = HERE / "fontes"
FOTOS = HERE / "fotos"
SLOOP = HERE / "sloop"


def b64(path):
    return base64.b64encode(path.read_bytes()).decode("ascii")


def jpg(name):
    return "data:image/jpeg;base64," + b64(FOTOS / name)


def sloop(nome, classe, rotulo=""):
    # Palavras da Sloop Script já convertidas em desenho (fonte/sloop/*.svg)
    svg = (SLOOP / f"{nome}.svg").read_text()
    acess = f'role="img" aria-label="{rotulo}"' if rotulo else 'aria-hidden="true"'
    return svg.replace("<svg ", f'<svg class="{classe}" fill="currentColor" {acess} ', 1)


FONTES = {
    "F_FINA": b64(FONTS / "NotoSerifDevaCond-ExtraLight.woff2"),
    "F_LEVE": b64(FONTS / "NotoSerifDevanagariCondensed-Light.woff2"),
}

WA = "https://wa.me/5585992201110?text="
WA_GERAL = WA + "Ol%C3%A1%2C%20Let%C3%ADcia%21%20Vim%20pelo%20seu%20link%20da%20bio%20e%20quero%20saber%20mais."
WA_AG = WA + "Ol%C3%A1%21%20Vim%20pelo%20link%20da%20bio%20e%20quero%20uma%20proposta%20da%20Ag%C3%AAncia%20Lema%20Digital."
WA_CONS = WA + "Ol%C3%A1%21%20Vim%20pelo%20link%20da%20bio%20e%20quero%20agendar%20uma%20consultoria%20estrat%C3%A9gica."

SETA = '<svg class="seta" width="14" height="10" viewBox="0 0 14 10" fill="none" aria-hidden="true"><path d="M0 5h12.5M8.5 1l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>'
ZAP = '<svg class="zap" viewBox="0 0 24 24" aria-hidden="true"><path d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 0 1-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 0 1-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 0 1 2.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0 0 12.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 0 0 5.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 0 0-3.48-8.413Z"/></svg>'

STYLE = """
  @font-face{font-family:'Serif Leve';font-weight:200;font-style:normal;font-display:swap;src:url(data:font/woff2;base64,F_FINA) format('woff2');}
  @font-face{font-family:'Serif Leve';font-weight:300;font-style:normal;font-display:swap;src:url(data:font/woff2;base64,F_LEVE) format('woff2');}

  :root{
    --bordo:#5b0015; --bordo-escuro:#43000f; --marfim:#f7f2e0; --rosa:#e8a7b7; --branco:#ffffff;
    --bordo-suave:rgba(91,0,21,0.72); --marfim-suave:rgba(247,242,224,0.76);
    --linha-bordo:rgba(91,0,21,0.18); --linha-marfim:rgba(247,242,224,0.22);
    --margem:24px;
    --f-titulo:'Serif Leve','Noto Serif Devanagari',Georgia,serif;
    --f-texto:Arial,'Helvetica Neue',Helvetica,sans-serif;
  }

  *{box-sizing:border-box;}
  html{scroll-behavior:smooth;-webkit-text-size-adjust:100%;}
  body{margin:0;background:var(--bordo-escuro);color:var(--bordo);font-family:var(--f-texto);font-size:15px;line-height:1.6;-webkit-font-smoothing:antialiased;}
  img{display:block;max-width:100%;}
  a{color:inherit;text-decoration:none;}
  :focus-visible{outline:2px solid var(--rosa);outline-offset:3px;}
  h1,h2,h3,p,ul,figure{margin:0;}
  .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;}

  .page{max-width:480px;margin:0 auto;background:var(--marfim);overflow:hidden;}

  .bordo{background:var(--bordo);color:var(--marfim);}
  .marfim{background:var(--marfim);color:var(--bordo);}
  .rosa{background:var(--rosa);color:var(--bordo);}
  .secao{padding:64px var(--margem);}
  .centro{text-align:center;}

  /* tipografia */
  .rotulo{font-family:var(--f-texto);font-weight:700;font-size:11px;line-height:16px;letter-spacing:0.16em;text-transform:uppercase;}
  .titulo{font-family:var(--f-titulo);font-weight:200;font-size:46px;line-height:1;letter-spacing:-0.03em;}
  .bordo .rotulo{color:var(--rosa);}
  .marfim .rotulo{color:var(--bordo-suave);}
  .bordo .titulo,.marfim .titulo,.rosa .titulo{margin-top:12px;}

  /* botão em pílula */
  .pilula{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 26px;border-radius:999px;font-family:var(--f-texto);font-weight:700;font-size:12px;letter-spacing:0.16em;text-transform:uppercase;transition:background-color .2s ease,color .2s ease,transform .2s ease;}
  .pilula:active{transform:scale(0.98);}
  .pilula-marfim{background:var(--marfim);color:var(--bordo);}
  .pilula-marfim:hover{background:var(--rosa);}
  .pilula-bordo{background:var(--bordo);color:var(--marfim);}
  .pilula-bordo:hover{background:var(--bordo-escuro);}
  .zap{width:18px;height:18px;fill:currentColor;flex-shrink:0;}

  /* herói */
  .heroi{position:relative;overflow:hidden;background:var(--bordo-escuro);color:var(--marfim);padding:40px var(--margem) 52px;text-align:center;}
  .heroi-fundo{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 30%;filter:grayscale(1) brightness(0.6) contrast(1.05);transform:scale(1.12);}
  .heroi::before{content:"";position:absolute;inset:0;z-index:1;background:var(--bordo);opacity:0.62;mix-blend-mode:multiply;}
  .heroi-miolo{position:relative;z-index:2;}
  .prazer{display:block;width:112px;margin:0 auto 14px;color:var(--rosa);animation:subir .9s cubic-bezier(.2,.7,.2,1) .1s both;}
  .nome{position:relative;z-index:2;display:block;font-family:var(--f-titulo);font-weight:200;font-size:clamp(70px,22vw,96px);line-height:0.86;letter-spacing:-0.03em;white-space:nowrap;}
  .nome-1{margin-bottom:-0.3em;animation:subir .9s cubic-bezier(.2,.7,.2,1) .2s both;}
  .nome-2{margin-top:-0.28em;animation:subir .9s cubic-bezier(.2,.7,.2,1) .4s both;}
  .moldura-foto{position:relative;display:block;width:min(52vw,200px);margin:0 auto;}
  .moldura-foto img{width:100%;aspect-ratio:4/5;object-fit:cover;animation:revelar 1.2s cubic-bezier(.2,.7,.2,1) both;}
  .lateral{position:absolute;top:50%;width:84px;margin-top:-16px;font-size:9px;line-height:14px;letter-spacing:0.18em;color:var(--marfim);}
  .lateral-esq{right:calc(100% + 14px);text-align:right;}
  .lateral-dir{left:calc(100% + 14px);text-align:left;}

  @keyframes subir{from{opacity:0;transform:translateY(12px);}to{opacity:1;transform:none;}}
  @keyframes revelar{from{opacity:0;transform:scale(1.04);}to{opacity:1;transform:none;}}

  /* promessa */
  .promessa .frase{margin-top:18px;font-family:var(--f-titulo);font-weight:200;font-size:48px;line-height:0.98;letter-spacing:-0.03em;}
  .promessa .complemento{margin-top:10px;font-family:var(--f-titulo);font-weight:200;font-size:32px;line-height:1.05;letter-spacing:-0.03em;color:var(--rosa);}
  .promessa .texto{margin:22px auto 0;max-width:34ch;font-size:14px;line-height:1.65;color:var(--marfim-suave);}
  .promessa .pilula{margin-top:28px;}

  /* serviços */
  .servicos-intro{margin-top:12px;font-size:14px;line-height:1.55;color:var(--bordo-suave);}
  .lista-servicos{margin-top:36px;border-top:1px solid var(--linha-bordo);}
  .servico{display:block;padding:26px 0 28px;border-bottom:1px solid var(--linha-bordo);}
  .servico h3{margin-top:8px;font-family:var(--f-titulo);font-weight:200;font-size:38px;line-height:1;letter-spacing:-0.03em;}
  .servico p.desc{margin-top:10px;font-size:14px;line-height:1.6;color:var(--bordo-suave);}
  .servico .pilula{margin-top:18px;}
  .servico:hover .pilula{background:var(--bordo-escuro);}
  .servico:hover .seta{transform:translateX(3px);}
  .seta{transition:transform .2s ease;}

  /* frase de impacto */
  .impacto{padding:72px var(--margem);text-align:center;}
  .impacto p{font-family:var(--f-titulo);font-weight:200;font-size:clamp(52px,15vw,66px);line-height:0.95;letter-spacing:-0.03em;}

  /* feedbacks */
  .feedbacks{padding-left:0;padding-right:0;}
  .feedbacks .cab{padding:0 var(--margem);}
  .numeros{display:grid;grid-template-columns:repeat(3,1fr);margin:36px var(--margem) 0;padding:0;border-top:1px solid var(--linha-marfim);border-bottom:1px solid var(--linha-marfim);}
  .numeros li{list-style:none;padding:18px 6px;text-align:center;}
  .numeros li + li{border-left:1px solid var(--linha-marfim);}
  .numeros b{display:block;white-space:nowrap;font-family:var(--f-titulo);font-weight:200;font-size:27px;line-height:1;letter-spacing:-0.03em;}
  .numeros span{display:block;margin-top:8px;font-size:11px;line-height:1.4;color:var(--marfim-suave);}
  .trilho{margin-top:36px;overflow-x:auto;scrollbar-width:none;}
  .trilho::-webkit-scrollbar{display:none;}
  .faixa{display:flex;gap:14px;width:max-content;padding:4px 24px;}
  .trilho.anda{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent);}
  .anda .faixa{padding-left:0;padding-right:0;animation:deslizar 40s linear infinite;}
  .anda:hover .faixa,.anda:active .faixa{animation-play-state:paused;}
  @keyframes deslizar{from{transform:translateX(0);}to{transform:translateX(calc(-50% - 7px));}}
  .print{flex-shrink:0;width:256px;height:256px;padding:0;border:0;border-radius:28px;overflow:hidden;background:var(--branco);cursor:zoom-in;}
  .print img{width:100%;height:100%;object-fit:cover;}
  .dica{margin-top:16px;text-align:center;font-size:12px;letter-spacing:0.04em;color:var(--marfim-suave);}
  .zoom{width:min(92vw,560px);max-width:none;padding:0;border:0;border-radius:28px;overflow:hidden;background:var(--branco);}
  .zoom::backdrop{background:rgba(67,0,15,0.88);}
  .zoom img{width:100%;}
  .zoom button{position:absolute;top:12px;right:12px;width:36px;height:36px;border:0;border-radius:999px;background:var(--bordo);color:var(--marfim);font:700 18px/1 var(--f-texto);cursor:pointer;}

  /* sobre */
  .colagem{position:relative;height:330px;margin:0 auto 36px;max-width:330px;}
  .colagem .atras{position:absolute;top:10px;left:8px;width:150px;padding:6px;background:var(--branco);border:1px solid #e6dfcb;transform:rotate(-6deg);}
  .colagem .atras img{width:100%;aspect-ratio:3/4;object-fit:cover;}
  .colagem .frente{position:absolute;right:6px;top:40px;width:210px;padding:9px 9px 34px;background:var(--branco);border:1px solid #e6dfcb;transform:rotate(3deg);}
  .colagem .frente img{width:100%;aspect-ratio:1/1;object-fit:cover;}
  .colagem .disco{position:absolute;top:22px;right:0;width:40px;height:40px;border-radius:50%;background:radial-gradient(circle,var(--rosa) 0 5px,var(--bordo) 5.5px 100%);z-index:2;}
  .sobre .texto{margin-top:20px;}
  .sobre .texto p + p{margin-top:14px;}
  .sobre .texto b{color:var(--bordo);}
  .fatos{margin:26px 0 0;padding:0;list-style:none;border-top:1px solid var(--linha-bordo);}
  .fatos li{padding:14px 0;border-bottom:1px solid var(--linha-bordo);font-weight:700;line-height:1.45;}
  .fatos .rotulo{display:block;margin-bottom:4px;font-size:10px;}
  .fe{margin-top:28px;font-family:var(--f-titulo);font-weight:300;font-size:28px;line-height:1.15;letter-spacing:-0.02em;}
  .sobre .pilula{margin-top:26px;}

  /* missão */
  .missao .rotulo{color:var(--bordo);}
  .missao .frase{margin-top:18px;font-family:var(--f-titulo);font-weight:200;font-size:38px;line-height:1.06;letter-spacing:-0.03em;}
  .missao .texto{margin:20px auto 0;max-width:34ch;font-size:14px;line-height:1.65;}

  /* o que eu resolvo */
  .lista-resolvo{margin-top:30px;padding:0;list-style:none;}
  .lista-resolvo li{display:grid;grid-template-columns:10px 1fr;gap:16px;padding:16px 0;border-top:1px solid var(--linha-marfim);}
  .lista-resolvo li:first-child{border-top:0;padding-top:0;}
  .ponto{width:7px;height:7px;margin-top:8px;border-radius:50%;background:var(--rosa);}
  .lista-resolvo b{display:block;font-size:15px;line-height:1.4;}
  .lista-resolvo span{display:block;margin-top:3px;font-size:14px;line-height:1.5;color:var(--marfim-suave);}

  /* contato */
  .contato .texto{margin-top:14px;color:var(--bordo-suave);}
  .contato .pilula{margin-top:26px;min-height:54px;padding:0 30px;}
  .assinatura-sloop{display:block;width:230px;margin:40px auto 0;color:var(--bordo);}

  /* rodapé */
  .rodape{padding:36px var(--margem) 40px;background:var(--bordo);color:var(--marfim);text-align:center;border-top:1px solid var(--linha-marfim);}
  .rodape .rotulo{font-size:10px;color:var(--rosa);}
  .rodape .rotulo b{color:var(--marfim);}
  .rodape .frase{margin-top:12px;font-family:var(--f-titulo);font-weight:300;font-size:22px;line-height:1.2;}
  .rodape small{display:block;margin-top:12px;font-size:11px;color:var(--marfim-suave);}

  @media (max-width:360px){
    .titulo{font-size:40px;}
    .promessa .frase{font-size:42px;}
    .lateral{width:70px;}
  }
  @media (prefers-reduced-motion:reduce){
    html{scroll-behavior:auto;}
    *,*::before,*::after{animation:none !important;transition:none !important;}
  }
"""
for k, v in FONTES.items():
    STYLE = STYLE.replace(k, v)


DEPOIMENTOS = [
    ("d1.jpg", "Print de depoimento de cliente: Saí total da zona de conforto. Obrigada pelas orientações e apoio. Vocês são excelentes!"),
    ("d2.jpg", "Prints de depoimento de cliente: Lema é de fato uma empresa em plena expansão, com excelentes profissionais."),
    ("d3.jpg", "Print de depoimento de cliente: Estou muito feliz e honrado de poder ter uma equipe extraordinária como essa."),
    ("d4.jpg", "Print de depoimento do cliente Luciano: Estou encantado com tudo que estou vendo, e o site ficou sensacional."),
]


def prints():
    return "".join(
        f'<button type="button" class="print"><img src="{jpg(f)}" alt="{alt}"></button>'
        for f, alt in DEPOIMENTOS
    )


def servico(rotulo, nome, desc, cta, link):
    return f"""
    <a class="servico" href="{link}" target="_blank" rel="noopener">
      <p class="rotulo">{rotulo}</p>
      <h3>{nome}</h3>
      <p class="desc">{desc}</p>
      <span class="pilula pilula-bordo">{cta}{SETA}</span>
    </a>"""


def resolvo(titulo, texto):
    return f'<li><span class="ponto" aria-hidden="true"></span><p><b>{titulo}</b><span>{texto}</span></p></li>'


SCRIPT = """
<script>
(function(){
  var trilho=document.querySelector('.trilho'), faixa=trilho&&trilho.querySelector('.faixa');
  if(faixa&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
    Array.prototype.slice.call(faixa.children).forEach(function(b){
      var c=b.cloneNode(true); c.setAttribute('aria-hidden','true'); c.tabIndex=-1; c.querySelector('img').alt=''; faixa.appendChild(c);
    });
    trilho.classList.add('anda');
  }
  var d=document.getElementById('zoom'); if(!d||!d.showModal) return;
  var img=d.querySelector('img');
  document.querySelectorAll('.print').forEach(function(b){
    b.addEventListener('click',function(){var i=b.querySelector('img');img.src=i.src;img.alt=i.alt||'Print de depoimento';d.showModal();});
  });
  d.addEventListener('click',function(e){if(e.target===d||e.target.tagName==='BUTTON')d.close();});
})();
</script>
"""

BODY = f"""
<div class="page">

<header class="heroi">
  <img class="heroi-fundo" src="{jpg('capa.jpg')}" alt="">
  <div class="heroi-miolo">
    <h1>
      <span class="sr">Prazer, Letícia Marques</span>
      {sloop("prazer", "prazer")}
      <span class="nome nome-1" aria-hidden="true">Letícia</span>
      <span class="moldura-foto">
        <img src="{jpg('retrato.jpg')}" alt="Letícia Marques sorrindo">
        <span class="rotulo lateral lateral-esq" aria-hidden="true">Marketing</span>
        <span class="rotulo lateral lateral-dir" aria-hidden="true">com<br>essência</span>
      </span>
      <span class="nome nome-2" aria-hidden="true">Marques.</span>
    </h1>
  </div>
</header>

<section class="secao bordo promessa centro">
  <p class="rotulo">Minha promessa</p>
  <p class="frase">Marketing bom começa antes do post.</p>
  <p class="complemento">Começa com a sua essência.</p>
  <p class="texto">Antes de pensar em formato, trend ou frequência, eu olho para quem você é, no que você acredita e com quem você quer falar. É daí que nasce o conteúdo que conecta, gera movimento e traz resultado.</p>
  <a class="pilula pilula-marfim" href="{WA_GERAL}" target="_blank" rel="noopener">{ZAP}Fale comigo aqui</a>
</section>

<section class="secao marfim servicos">
  <p class="rotulo">O que eu faço</p>
  <h2 class="titulo">Meus serviços</h2>
  <p class="servicos-intro">Toque no serviço e fale direto comigo no WhatsApp.</p>
  <div class="lista-servicos">
    {servico("Para empresas · Sob proposta", "Agência Lema Digital",
             "Estratégia, conteúdo, tráfego pago e estrutura comercial para o seu negócio sair do lugar e vender com constância.",
             "Quero uma proposta", WA_AG)}
    {servico("Individual · Sob medida", "Consultoria estratégica",
             "Um olhar para o que vem antes do post: diagnóstico, posicionamento e plano de conteúdo para o seu momento.",
             "Quero agendar", WA_CONS)}
  </div>
</section>

<section class="rosa impacto">
  <p>O movimento gera resultado.</p>
</section>

<section class="secao bordo feedbacks">
  <div class="cab centro">
    <p class="rotulo">Quem já trabalhou com a gente</p>
    <h2 class="titulo">Feedbacks de clientes</h2>
  </div>
  <ul class="numeros">
    <li><b>+R$ 3 mi</b><span>em vendas geradas no digital</span></li>
    <li><b>+50</b><span>empresas atendidas pela agência</span></li>
    <li><b>3 países</b><span>Brasil, Estados Unidos e Portugal</span></li>
  </ul>
  <div class="trilho">
    <div class="faixa">{prints()}</div>
  </div>
  <p class="dica">toque no print para ampliar</p>
  <dialog class="zoom" id="zoom"><button type="button" aria-label="Fechar">×</button><img src="" alt=""></dialog>
</section>

<section class="secao marfim sobre">
  <div class="colagem" aria-hidden="true">
    <figure class="atras"><img src="{jpg('s_livro.jpg')}" alt=""></figure>
    <span class="disco"></span>
    <figure class="frente"><img src="{jpg('polaroide_sobre.jpg')}" alt=""></figure>
  </div>
  <p class="rotulo">Quem está por trás</p>
  <h2 class="titulo">Sobre mim</h2>
  <div class="texto">
    <p>Sou jornalista de formação e trabalho com marketing desde 2019. Passei pelo marketing de influência e pelo de conteúdo, e aprendi cedo que post bonito sem direção não sustenta uma marca.</p>
    <p>Hoje sou sócia da <b>Agência Lema Digital</b> ao lado do meu esposo, parceiro de negócio há 4 anos. Na agência, cuido do que vem antes do post: entender a essência de cada marca para que o conteúdo fale com quem precisa ouvir.</p>
  </div>
  <ul class="fatos">
    <li><span class="rotulo">Antes da agência, trabalhei em</span>Cegás, Companhia Docas do Ceará (Porto do Mucuripe) e CREF5</li>
    <li><span class="rotulo">Vendas geradas no digital</span>Mais de R$ 3 milhões</li>
    <li><span class="rotulo">Empresas atendidas pela agência</span>Mais de 50, no Brasil, nos Estados Unidos e em Portugal</li>
  </ul>
  <p class="fe">Tudo o que construímos é para a glória de Deus.</p>
  <a class="pilula pilula-bordo" href="{WA_GERAL}" target="_blank" rel="noopener">{ZAP}Fale comigo aqui</a>
</section>

<section class="secao rosa missao centro">
  <p class="rotulo">Minha missão</p>
  <p class="frase">Ajudar marcas a comunicarem quem são de verdade, com estratégia e excelência, para a glória de Deus.</p>
  <p class="texto">Marca que conhece a própria essência se posiciona com clareza. E quando a mensagem é clara, o conteúdo gera movimento.</p>
</section>

<section class="secao bordo resolvo">
  <p class="rotulo">Onde eu entro</p>
  <h2 class="titulo">O que eu resolvo</h2>
  <ul class="lista-resolvo">
    {resolvo("Perfil que não mostra quem você é", "Você entende a sua essência e passa a comunicar isso em cada post.")}
    {resolvo("Postar sem saber o que dizer", "Linha editorial e planejamento para você saber o que publicar e por quê.")}
    {resolvo("Perfil parado, sem constância", "Uma rotina de conteúdo possível de manter, com uma equipe junto com você.")}
    {resolvo("Conteúdo bonito que não vende", "Cada publicação passa a ter um papel no seu negócio.")}
    {resolvo("Marketing que não vira venda", "Estrutura comercial para transformar contato em cliente.")}
  </ul>
</section>

<section class="secao marfim contato centro">
  <p class="rotulo">Entre em contato</p>
  <h2 class="titulo">Vamos fazer acontecer.</h2>
  <p class="texto">É só me chamar no WhatsApp.</p>
  <a class="pilula pilula-bordo" href="{WA_GERAL}" target="_blank" rel="noopener">{ZAP}Fale comigo aqui</a>
  {sloop("assinatura", "assinatura-sloop", "Assinatura de Letícia Marques")}
</section>

<footer class="rodape">
  <p class="rotulo"><b>Letícia Marques</b> // Agência Lema Digital</p>
  <p class="frase">Feito para a glória de Deus.</p>
  <small>© 2026 Letícia Marques</small>
</footer>

</div>
""" + SCRIPT

TITLE = "Letícia Marques"
DESC = "Marketing bom começa antes do post: começa com a sua essência. Letícia Marques, sócia da Agência Lema Digital."

deploy = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESC}">
<meta name="theme-color" content="#5b0015">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESC}">
<style>{STYLE}</style>
</head>
<body>
{BODY}
</body>
</html>
"""

(HERE.parent / "index.html").write_text(deploy, encoding="utf-8")
print("index.html gerado:", len(deploy), "caracteres")
