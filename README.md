# Elsword Clássico — site

Versão web do guia do servidor Elsword Clássico: bosses, itens e sets com o simulador de aprimoramento, guia de up e "Meu Personagem" com o simulador de build. Funciona sem internet e sem servidor.

## Abrir e publicar

- Para usar no computador, abra `site/index.html` no navegador.
- Para publicar, envie a pasta `site/` inteira para uma hospedagem de arquivos estáticos (Netlify Drop, GitHub Pages, Cloudflare Pages ou outra). As pastas `conteudo/` e `ferramentas/` não vão para a hospedagem.

Os perfis ficam salvos só no navegador em que foram criados. Limpar os dados do navegador apaga os perfis.

## Pastas

| Pasta | O que tem |
|---|---|
| `site/` | O site em si (HTML, CSS e JavaScript). |
| `conteudo/` | O conteúdo do guia: os JSON (bosses, sets, guia de up, personagens), os desenhos das peças, o emblema e o print de exemplo do painel de status. |
| `ferramentas/` | Os scripts que levam o conteúdo para dentro de `site/`. |

## Mudar o conteúdo

O conteúdo é uma cópia própria do site: mudar um JSON aqui não muda o app, e o contrário também vale.

Depois de editar qualquer arquivo de `conteudo/`, rode na raiz do projeto:

```bash
python ferramentas/gerar_dados.py
```

Para só conferir se o site está em dia com `conteudo/`, sem gravar nada:

```bash
python ferramentas/gerar_dados.py --conferir
```

## Leitura do print

Na tela do perfil, o botão "Escolher print" lê os números do painel de status (aba "Dungeon Stat."). A leitura roda no próprio navegador e não envia nada para a internet. As seis resistências (a linha de ícones embaixo do painel) ainda são digitadas à mão.

O print precisa ser uma captura de tela (tecla Print Screen). Foto da tela tirada com o celular não funciona.
