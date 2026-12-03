# ADR-0013: CSS próprio a partir do protótipo; sem Bootstrap

- **Status:** Aceito
- **Data:** 2026-10-22
- **Sprint:** S3/S4
- **Autor(es):** Guilherme (PO); a aceitar pelo grupo

## Contexto
Até a S3 as telas usavam Bootstrap 5 via CDN com as classes padrão (`navbar`, `card`, `btn-success`…): rápido para começar, mas a cara era "Bootstrap genérico" e o site não tinha identidade. Na S3 o grupo fechou um **protótipo mobile** (8 telas, 390×844, fonte Manrope, verde `#1F6F43` sobre creme `#F4F3EE`, cards arredondados, nav inferior, abas da cozinha roláveis). Para aplicar o protótipo havia duas saídas: sobrescrever o Bootstrap classe por classe, ou escrever o CSS do zero.

## Alternativas consideradas
- **Manter o Bootstrap e sobrescrever** — cada componente vira uma briga de especificidade (`.btn-success` × a cor do protótipo, `.card` × raio/sombra, grid 12 colunas que o protótipo não usa). Dois sistemas de design no mesmo HTML; ninguém sabe explicar qual regra está valendo.
- **Tailwind** — cumpre o protótipo, mas é mais uma ferramenta de build (ou um CDN de 300 KB em dev) e o HTML fica ilegível para quem está aprendendo CSS.
- **Uma folha de estilo própria, pequena, derivada do protótipo** — ~450 linhas em `static/css/merenda.css`, organizada em seções (tokens → base → moldura → componentes → telas → painel → impressão). Zero dependência de CSS externo; só a fonte do Google Fonts.

## Decisão
Remover o Bootstrap (CSS e JS) e usar **só `static/css/merenda.css`**, servido pelo `staticfiles` do Django (`{% static %}` no `base.html`).

Regras decididas junto:
- **Tokens em `:root`** (`--verde`, `--creme`, `--raio-g`, `--fonte`…): a cor do protótipo existe num lugar só. Mudou o protótipo, muda a variável.
- **Mobile-first**: o celular é o padrão (largura máxima 480 px para o aluno, 760 px para o painel); desktop só ganha largura e, em poucas listas, duas colunas. Não há grid de 12 colunas.
- **Nomes em português e por componente** (`.card`, `.btn--primario`, `.dia-semana`, `.linha`, `.abas`): quem lê o template entende a tela sem abrir o CSS. Nada de classe utilitária por propriedade (`mb-3`, `d-flex`) — exceto meia dúzia de utilitários explícitos (`.texto-2`, `.centro`, `.mt-auto`).
- **Sem `style=""` inline nos templates**: estado visual é classe (`.acao--confirmado`, `.linha--hoje`), e o único inline permitido é o valor calculado no servidor (`width: X%` das barras, via `widthratio`).
- **Ícones em SVG inline** por um único parcial (`templates/_icone.html`), coloridos por `currentColor`. Sem biblioteca de ícones nem emoji na interface.
- **HTMX e Alpine ficam como no ADR-0004.** O CSS só desenha; o toggle continua trocando o parcial no servidor. O Alpine ganhou um uso a mais na tela de avaliação (acender as estrelas até a escolhida), que é estado só do navegador.
- **Formulários**: os campos continuam sendo renderizados pelo Django (`{{ campo }}`) via `templates/_campo.html`; o CSS estiliza pela tag (`.campo input`), sem precisar de `attrs` nos widgets. O "repetiria" do `BooleanField` vira dois rádios `true`/`false` com o mesmo `name` — o `CheckboxInput` entende ambos.
- **Valores de configuração nos templates** (horário de corte, horário do jantar, validade do código) vêm de um context processor (`merenda/context.py`), não de cada view.

## Consequências
- Positivas: identidade visual igual ao protótipo; sem dependência de framework CSS; cada regra tem um nome e um motivo que o grupo consegue explicar; página mais leve (−200 KB de Bootstrap).
- Negativas: componentes que o Bootstrap dava de graça (modal, dropdown, toast) agora não existem — se precisarmos, escrevemos ou aceitamos o padrão do navegador; quem entrar no projeto precisa ler o `merenda.css` (uma leitura de 10 minutos). O teste do toggle da semana passou a conferir `aria-pressed="true"` em vez do emoji ✅ (o estado é semântico, não um caractere).
- Saber explicar: variáveis CSS (`--verde`) e por que ficam em `:root`; mobile-first e `max-width` × grid de colunas; especificidade e por que sobrescrever framework é frágil; `currentColor` em SVG inline; `position: fixed` + `padding-bottom` da nav inferior; o que é um context processor.
