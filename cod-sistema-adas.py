# Código do Sistema ADAS
## conversor
def converter_km_para_metros(valor_km):
  valor_convertido = valor_km / 3.6
  return valor_convertido

## Exigências A - Fusão de Sensores
def dis_validada(sens_radar, sens_lidar, sens_camera):
  if sens_radar > sens_lidar:
    if sens_lidar > sens_camera:
      return sens_lidar
    elif sens_radar > sens_camera:
      return sens_camera
    else:
      return sens_radar
  else:
    if sens_radar > sens_camera:
      return sens_radar
    elif sens_lidar > sens_camera:
      return sens_camera
    else:
      return sens_lidar

## Exigências B - Modos de Condução e distância segura
def tempo_reacao():
  opcao = int(input('''Nível de sensibilidade ADAS:
    Opção 1 (esportivo) = 1.0 seg
    Opção 2 (normal) = 1.5 seg
    Opção 3 (seguro) = 2.0 seg
    Digite o número da opção: '''))
  if opcao == 1:
    valor_tempo = 1.0
  elif opcao == 2:
    valor_tempo = 1.5
  elif opcao == 3:
    valor_tempo = 2.0
  return valor_tempo

def frenagem(vel_atual_ms, atrito):
  frenagem = (vel_atual_ms ** 2) / (2 * atrito * 9.81)
  return frenagem

def dis_seg(vel_atual_ms, tempo_reacao, frenagem):
  dis_seg = vel_atual_ms * tempo_reacao + frenagem
  return dis_seg

## Exigências C - Colisão frontal
def analise_colisao(vel_rel, dis_val, dis_seg):
  if vel_rel <= 0 or dis_val >= dis_seg:
    return 1
  elif (dis_val < dis_seg) and (dis_val >= dis_seg * 0.5):
    return 2
  else:
    return 3

def status_frontal(analise_colisao):
    if analise_colisao == 1:
        mensagem = 'SEGURO'
    elif analise_colisao == 2:
        mensagem = 'ATENÇÃO'
    else:
        mensagem = 'RISCO DE COLISÃO'
    return mensagem

def status_aeb(analise_colisao):
    if analise_colisao < 3:
        mensagem = 'não acionado'
    else:
        mensagem = 'ACIONADO'
    return mensagem


## Exigências D - Assistente de Faixa
def ajuste_margem(vel_atual):
  if vel_atual > 80:
    margem = 0.5 + (vel_atual - 80) * 0.01
  else:
    margem = 0.5
  return margem

def invasao(dis_faixa, margem):
  if dis_faixa < margem:
    mensagem = 'PERIGO DE INVASAO'
  elif dis_faixa < margem + 0.2:
    mensagem = 'ATENCAO'
  else:
    mensagem = 'NORMAL'
  return mensagem

# Exigências E - Status FINAL
def status_adas(status_frontal, inv_dir, inv_esq):
    if status_frontal == 'RISCO DE COLISÃO' or inv_dir == 'PERIGO DE INVASAO' or inv_esq == 'PERIGO DE INVASAO':
        mensagem = 'INTERVENÇÃO CRÍTICA EXIGIDA'
    elif status_frontal == 'ATENÇÃO' or inv_dir == 'ATENCAO' or inv_esq == 'ATENCAO':
        mensagem = 'ATENCAO'
    else:
        mensagem = 'NORMAL'
    return mensagem


# main
vel_atual = float(input('Velocidade do veículo atual (km/h): '))
vel_frente = float(input('Velocidade do veículo à frente (km/h): '))
vel_rel = vel_atual - vel_frente

sens_radar = float(input('Leitura do sensor radar (metros): '))
sens_lidar = float(input('Leitura do sensor lidar (metros): '))
sens_camera = float(input('Leitura do sensor câmera (metros): '))
atrito = float(input('Atrito da via (ex: 0.8 - seca, 0.4 - molhada, 0.25 - baixa aderência): '))
tempo_reacao = tempo_reacao()

dis_faixa_esq = float(input('Distância da faixa esquerda (metros): '))
dis_faixa_dir = float(input('Distância da faixa direita (metros): '))
dis_val = round(dis_validada(sens_radar, sens_lidar, sens_camera),2)

vel_atual_ms = converter_km_para_metros(vel_atual)
frenagem = frenagem(vel_atual_ms, atrito)
dis_seg = round(dis_seg(vel_atual_ms, tempo_reacao, frenagem),2)

analise_colisao = analise_colisao(vel_rel, dis_val, dis_seg)
status_aeb = status_aeb(analise_colisao)
status_frontal = status_frontal(analise_colisao)

margem = round(ajuste_margem(vel_atual), 2)
inv_esq = invasao(dis_faixa_esq, margem)
inv_dir = invasao(dis_faixa_dir, margem)
status_adas = status_adas(status_frontal, inv_dir, inv_esq)

print(f'''
    Distância válida: {dis_val}m
    Distância segura: {dis_seg}m
    Status frontal: {status_frontal}
    AEB: {status_aeb}
    Margem lateral exigida: {margem}m
    Faixa esquerda: {inv_esq}
    Faixa direita: {inv_dir}
    STATUS GERAL: {status_adas}
''')
