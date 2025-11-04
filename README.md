Atividade 2: Respostas e Entrega (Implantação Contínua)

Este documento apresenta as respostas às questões conceituais e os resultados da implementação do pipeline de Implantação Contínua (CD) usando GitHub Actions.

🧠 Perguntas rápidas

O que é CD e qual sua relação com CI?

CD (Continuous Delivery/Deployment ou Entrega/Implantação Contínua) é a prática de automatizar a publicação do software em um ambiente (como homologação ou produção) após ele ter sido aprovado.

A sua relação com o CI (Integração Contínua) é sequencial e direta:

    Primeiro, o CI (Integração) roda os testes para validar que o novo código é seguro e funcional.

    Depois, o CD (Implantação) pega o código aprovado pelo CI e o publica automaticamente, tornando-o disponível para os usuários.

Em resumo, o CI verifica a qualidade, e o CD entrega essa qualidade ao usuário.

Quais são os benefícios da entrega contínua?

Os principais benefícios são:

    Velocidade: Novas funcionalidades e correções de bugs chegam aos usuários muito mais rápido, reduzindo o tempo entre a ideia e a entrega.

    Confiabilidade: O processo de implantação é automatizado, padronizado e repetível. Isso elimina erros manuais que frequentemente ocorrem em deploys manuais.

    Redução de Risco: Como as implantações são menores e mais frequentes, é muito mais fácil identificar a causa de um problema (se ocorrer) e corrigi-lo rapidamente.

    Feedback Rápido: A equipe pode validar novas ideias com usuários reais mais cedo, permitindo ajustar o produto com base no uso real, e não apenas em suposições.

📋 3. Entrega da Atividade

Tarefas Obrigatórias (Executadas)

O workflow deploy.yml foi criado e configurado com sucesso. Após o push para a branch main, o pipeline foi executado:

    A etapa de Checkout baixou o código.

    A etapa "Publicar no GitHub Pages" (usando a Action peaceiris/actions-gh-pages) foi executada.

    A Action criou automaticamente uma branch chamada gh-pages e publicou o arquivo index.html nela.

    O GitHub Pages foi ativado para servir o site a partir dessa branch.

Resultado: O site foi publicado com sucesso e está acessível no seguinte link:

➡️ https://[seu-usuário].github.io/ci-cd-teste/

Tarefa Bônus (Executada)

A tarefa bônus foi implementada com sucesso. O workflow foi modificado para criar um pipeline unificado de CI/CD com dois jobs sequenciais: test e deploy.

    O job test foi configurado para rodar primeiro, executando os testes do pytest (da atividade anterior).

    O job deploy foi configurado com uma dependência (needs: test) e uma condição (if: success()).

Resultado: O deploy automático para o GitHub Pages agora só acontece se todos os testes do pytest passarem. Se um teste falhar, o job test falha e o job deploy é automaticamente pulado, protegendo o ambiente de produção contra código defeituoso.
