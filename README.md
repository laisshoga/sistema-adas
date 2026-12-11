# Sistema ADAS

Simulação em **Python** de um **Sistema Avançado de Assistência ao Condutor (ADAS)** no terminal, com validação de distância por múltiplos sensores, cálculo de distância segura, alerta de colisão frontal/AEB, monitoramento de faixa e consolidação do status geral.

## Sobre o Projeto

Este script em linha de comando modela regras de decisão de um sistema ADAS a partir de entradas informadas pelo usuário (velocidades, leituras de radar, LiDAR e câmera, coeficiente de atrito da via, sensibilidade de reação e distâncias das faixas laterais). Ao final da execução, o programa exibe um resumo com a distância validada, a distância segura calculada, os alertas por módulo e o status geral do sistema.

## Funcionalidades

* **Fusão e Validação de Sensores (`dis_validada`):** compara as leituras de radar, LiDAR e câmera e seleciona a mediana entre os três valores para reduzir leituras extremas.
* **Distância Segura e Modos de Sensibilidade (`tempo_reacao`, `frenagem`, `dis_seg`):** converte a velocidade de km/h para m/s, aplica o tempo de reação conforme o modo escolhido (**Esportivo**: `1.0s`, **Normal**: `1.5s`, **Seguro**: `2.0s`), calcula a distância de frenagem com base no atrito da via e soma à distância percorrida durante o tempo de reação.
* **Alerta de Colisão Frontal e AEB (`analise_colisao`, `status_frontal`, `status_aeb`):** classifica a situação em **SEGURO**, **ATENÇÃO** ou **RISCO DE COLISÃO** e indica se a frenagem autônoma de emergência (**AEB**) está **ACIONADA** ou **não acionado**.
* **Assistente de Faixa (`ajuste_margem`, `invasao`):** ajusta dinamicamente a margem lateral mínima a partir de `80 km/h` e avalia as faixas esquerda e direita em **NORMAL**, **ATENCAO** ou **PERIGO DE INVASAO**.
* **Status Geral (`status_adas`):** consolida os alertas frontais e laterais em **NORMAL**, **ATENCAO** ou **INTERVENÇÃO CRÍTICA EXIGIDA**.

## Tecnologias Utilizadas

* **Python 3** (apenas recursos nativos da linguagem, sem bibliotecas externas)

## Como Rodar o Projeto

### Pré-requisitos

* **Python 3** instalado na máquina.

### Passo a passo

1. Clone este repositório:
   ```bash
   git clone [https://github.com/laisshoga/sistema-adas.git](https://github.com/laisshoga/sistema-adas.git)

2. Acesse a pasta do projeto:
```bash
cd sistema-adas

```


3. Execute o script:
```bash
python cod-sistema-adas.py

```


*(Se necessário, utilize `python3 cod-sistema-adas.py`.)*

## Como Usar

1. Informe a velocidade atual do veículo e a velocidade do veículo à frente (em `km/h`).
2. Digite as leituras dos sensores de radar, LiDAR e câmera (em metros) e o coeficiente de atrito da via.
3. Escolha a opção de sensibilidade do tempo de reação (`1`, `2` ou `3`).
4. Informe as distâncias em relação às faixas esquerda e direita (em metros) para visualizar o diagnóstico no terminal.

## Licença

Este projeto está sob a licença **MIT**. Consulte o arquivo `LICENSE` para mais detalhes.

## Autores

Desenvolvido por **Laiss Hoga**<sup>1</sup> e **Isadora de Menezes**<sup>2</sup>.

* GitHub<sup>1</sup>: [https://github.com/laisshoga](https://github.com/laisshoga)
* LinkedIn<sup>1</sup>: [https://linkedin.com/in/laisshoga](https://linkedin.com/in/laisshoga)
* GitHub<sup>2</sup>: [https://github.com/isademenezes](https://github.com/isademenezes)
* LinkedIn<sup>2</sup>: [https://linkedin.com/in/isadorademenezesbesilva](https://linkedin.com/in/isadorademenezesbesilva)

```[cite: 4]

```
