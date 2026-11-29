# Fundamentos de Segurança da Informação

## 1. Conceitos Centrais
- **Ativo:** Qualquer recurso de valor para a organização (dados, servidores, código-fonte, credenciais).
- **Vulnerabilidade:** Fraqueza ou falha em um sistema, código ou configuração que pode ser explorada.
- **Ameaça:** Qualquer agente ou evento potencial capaz de explorar uma vulnerabilidade e causar dano.
- **Risco:** Probabilidade de uma ameaça explorar uma vulnerabilidade multiplicada pelo impacto causado ao negócio.

## 2. Tríade CIA (Confidencialidade, Integridade e Disponibilidade)
- **Confidencialidade:** Garantia de que a informação seja acessada apenas por pessoas ou sistemas autorizados (ex.: criptografia, controle de acesso).
- **Integridade:** Garantia de que os dados não sejam alterados ou corrompidos de forma não autorizada (ex.: hashes, consultas parametrizadas, validação de entrada).
- **Disponibilidade:** Garantia de que sistemas e dados estejam acessíveis quando necessários (ex.: redundância, proteção contra DDoS, backups).

## 3. Boas Práticas Defensivas
- **Menor Privilégio (Least Privilege):** Usuários e serviços devem possuir apenas as permissões estritamente necessárias para executar suas funções.
- **Defesa em Profundidade:** Implementação de múltiplas camadas de controle (rede, aplicação, sistema operacional e dados).
- **Zero Trust (Confiança Zero):** Nunca confiar implicitamente; validar continuamente cada requisição, independentemente da origem.
- **Sanitização e Parametrização:** Nunca concatenar entradas de usuários diretamente em queries SQL, comandos de sistema ou saídas HTML.
