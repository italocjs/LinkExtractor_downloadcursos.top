# Extrator de Links Criptografados

## Descrição

Esta ferramenta foi desenvolvida para descriptografar links criptografados encontrados no site "downloadcursos.top".

## Compatibilidade

Esta ferramenta é **especificamente compatível** com:
- **Protetor de Links Master ADS MasterV3.0 By MagazineGommez** - http://bit.ly/SystemProtector

## Aviso Legal

**⚠️ ISENÇÃO DE RESPONSABILIDADE**: O desenvolvedor desta ferramenta **NÃO POSSUI NENHUMA RESPONSABILIDADE** sobre:
- O uso desta ferramenta
- O conteúdo dos links descriptografados

**Use por sua própria conta e risco.**

## Funcionalidades

- ✅ Extração automática de tokens de URLs
- ✅ Decodificação Base64 (incluindo dupla codificação)
- ✅ Descriptografia AES usando CryptoJS compatível
- ✅ Derivação de chave EVP_BytesToKey (padrão CryptoJS)
- ✅ Remoção automática de padding PKCS7
- ✅ Detecção automática de links/URLs no conteúdo descriptografado

## Como Usar

### Pré-requisitos

- **Python 3.x** instalado no sistema
  - Windows: Baixe em [python.org](https://www.python.org/downloads/)
  - Linux: `sudo apt install python3 python3-pip` (Ubuntu/Debian) ou equivalente
  - macOS: `brew install python3` ou baixe em [python.org](https://www.python.org/downloads/)

### Instalação

1. Clone ou baixe este repositório

2. **Crie um ambiente virtual (altamente recomendado):**
```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
# Linux/macOS:
source venv/bin/activate

# Windows:
# venv\Scripts\activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

> **💡 Dica**: O uso de ambiente virtual (venv) é **altamente recomendado** para:
> - Isolar as dependências do projeto
> - Evitar conflitos com outras instalações Python
> - Manter um ambiente limpo e reproduzível

### Execução

```bash
# Se estiver usando ambiente virtual, ative-o primeiro:
source venv/bin/activate  # Linux/macOS
# ou: venv\Scripts\activate  # Windows

# Execute o script:
python3 extract.py
```

O script irá solicitar que você cole a URL completa contendo o token criptografado.

### Exemplo de Uso

```
Cole a URL completa: https://exemplo.com/link?token=VTJGc2RHVmtYMThOaVVwcn...
```

## Como Funciona

1. **Extração do Token**: O script extrai o parâmetro "token" da URL fornecida
2. **Decodificação Base64**: Realiza decodificação Base64 (detecta automaticamente dupla codificação)
3. **Análise do Formato**: Identifica se os dados seguem o formato padrão CryptoJS com cabeçalho "Salted__"
4. **Derivação de Chave**: Utiliza o algoritmo EVP_BytesToKey com MD5 (compatível com CryptoJS)
5. **Descriptografia**: Aplica AES-256-CBC para descriptografar o conteúdo
6. **Remoção de Padding**: Remove o padding PKCS7 automaticamente
7. **Exibição do Resultado**: Mostra o conteúdo descriptografado (geralmente um link ou URL)

## Detalhes Técnicos

- **Algoritmo de Criptografia**: AES-256-CBC
- **Derivação de Chave**: EVP_BytesToKey com MD5 (padrão CryptoJS)
- **Formato de Dados**: CryptoJS com cabeçalho "Salted__" + 8 bytes de salt
- **Codificação**: Base64 (com suporte a dupla codificação)
- **Padding**: PKCS7

## Dependências

- `pycryptodome`: Biblioteca de criptografia para Python
- Bibliotecas padrão: `base64`, `hashlib`, `urllib.parse`

## Limitações

- Funciona especificamente com o formato de criptografia CryptoJS AES
- Requer o conhecimento da senha utilizada na criptografia
- Testado com o sistema "Protetor de Links Master ADS MasterV3.0"
- Pode necessitar adaptações para outros protetores de link

## 💡 Dicas para Outros Sites

### Como encontrar a chave de descriptografia:

Se você quiser adaptar esta ferramenta para outros sites ou se a chave padrão mudar, siga estes passos:

1. **Abra o site** que possui links protegidos
2. **Abra as Ferramentas do Desenvolvedor** (F12 no navegador)
3. **Vá para a aba "Console" ou "Sources"**
4. **Procure por código JavaScript** similar a este:

```javascript
$('div.DivLinkConverter').find('a').addClass('ClassLinkConverter');
$('.ClassLinkConverter').each(
    function(){
    var link64 = atob("VTJGc2RHVmtYMThNaVVwcnIxcDhpS1NkQks...");     
    var linkcr = CryptoJS.AES.decrypt(link64, "391si8WU89ghkDB5"); // ← ESTA É A CHAVE!
    var plaintext = linkcr.toString(CryptoJS.enc.Utf8);
    $(this).attr("href", plaintext ); 
    $(this).attr("target","_blank");
    }
)
```

5. **Identifique a chave**: No exemplo acima, a chave é `"391si8WU89ghkDB5"`
6. **Atualize o script**: Substitua a variável `password` no arquivo Python pela nova chave encontrada

### Outras variações para procurar:
- `CryptoJS.AES.decrypt(data, "SUA_CHAVE_AQUI")`
- `AES.decrypt(encrypted, "CHAVE")`
- Procure por strings que parecem senhas próximas ao código de descriptografia

**Dica**: Use Ctrl+F (ou Cmd+F no Mac) para procurar por "CryptoJS", "AES.decrypt", ou "decrypt" no código fonte da página.

## Estrutura do Projeto

```
/
├── extract.py  # Script principal
├── requirements.txt                    # Dependências do projeto
├── .gitignore                          # Arquivos ignorados pelo Git
└── README.md                          # Documentação (este arquivo)
```

---

**Versão**: 1.0  
**Linguagem**: Python 3.x  
**Compatibilidade**: Linux, Windows, macOS

---

> **📝 Nota**: Este README foi criado com o auxílio de Inteligência Artificial.
