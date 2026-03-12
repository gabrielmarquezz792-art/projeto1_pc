import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, "pt_BR.UTF-8")

# ENTRADAS
capital = float(input("Capital inicial: "))
aporte = float(input("Aporte mensal: "))
meses = int(input("Prazo (meses): "))
cdi_anual = float(input("CDI anual (%): ")) / 100
perc_cdb = float(input("Percentual do CDI - CDB (%): ")) / 100
perc_lci = float(input("Percentual do CDI - LCI (%): ")) / 100
taxa_fii = float(input("Rentabilidade base do FII (%): ")) / 100
meta = float(input("Meta financeira (R$): "))

# CDI mensal
cdi_mensal = math.pow((1 + cdi_anual), 1/12) - 1

# TOTAL INVESTIDO
total_investido = capital + (aporte * meses)

# CDB
taxa_cdb = cdi_mensal * perc_cdb
montante_cdb = (capital * math.pow((1 + taxa_cdb), meses)) + (aporte * meses)
lucro_cdb = montante_cdb - total_investido
montante_cdb_liquido = total_investido + (lucro_cdb * 0.85)

# LCI/LCA
taxa_lci = cdi_mensal * perc_lci
montante_lci = (capital * math.pow((1 + taxa_lci), meses)) + (aporte * meses)

# POUPANÇA
taxa_poupanca = 0.005
montante_poupanca = (capital * math.pow((1 + taxa_poupanca), meses)) + (aporte * meses)

# FII
fii1 = random.uniform(-0.03, 0.03)
fii2 = random.uniform(-0.03, 0.03)
fii3 = random.uniform(-0.03, 0.03)
fii4 = random.uniform(-0.03, 0.03)
fii5 = random.uniform(-0.03, 0.03)

fii_taxa1 = taxa_fii * fii1
fii_taxa2 = taxa_fii * fii2
fii_taxa3 = taxa_fii * fii3
fii_taxa4 = taxa_fii * fii4
fii_taxa5 = taxa_fii * fii5

fii_m1 = (capital * math.pow((1 + fii_taxa1), meses)) + (aporte * meses)
fii_m2 = (capital * math.pow((1 + fii_taxa2), meses)) + (aporte * meses)
fii_m3 = (capital * math.pow((1 + fii_taxa3), meses)) + (aporte * meses)
fii_m4 = (capital * math.pow((1 + fii_taxa4), meses)) + (aporte * meses)
fii_m5 = (capital * math.pow((1 + fii_taxa5), meses)) + (aporte * meses)

media_fii = statistics.mean( (fii_m1, fii_m2, fii_m3, fii_m4, fii_m5) )
mediana_fii = statistics.median( (fii_m1, fii_m2, fii_m3, fii_m4, fii_m5) )
desvio_fii = statistics.stdev( (fii_m1, fii_m2, fii_m3, fii_m4, fii_m5) )

# DATAS
data_simulacao = datetime.date.today()
data_resgate = data_simulacao + datetime.timedelta(days=meses * 30)

# META
meta_atingida = (montante_cdb_liquido >= meta or montante_lci >= meta or montante_poupanca >= meta or media_fii >= meta)

# BLOCOS
blocos_cdb = int(montante_cdb_liquido / 1000)
blocos_lci = int(montante_lci / 1000)
blocos_poup = int(montante_poupanca / 1000)
blocos_fii = int(media_fii / 1000)

# RELATÓRIO

print("\n=====================================")
print("PyInvest - Simulador de Investimentos")
print("=====================================")
print(f"Data da simulação: {data_simulacao.strftime('%d/%m/%Y')}")
print(f"Data estimada de resgate: {data_resgate.strftime('%d/%m/%Y')}")
print("=====================================")

print(f"\nTOTAL INVESTIDO: {locale.currency(total_investido, grouping=True)}")

print("\n---RESULTADOS FINANCEIROS---")
print(f"CDB: {locale.currency(montante_cdb_liquido, grouping=True)}")
print("█" * blocos_cdb)

print(f"\nLCI/LCA: {locale.currency(montante_lci, grouping=True)}")
print("█" * blocos_lci)

print(f"\nPoupança: {locale.currency(montante_poupanca, grouping=True)}")
print("█" * blocos_poup)

print(f"\nFII (média): {locale.currency(media_fii, grouping=True)}")
print("█" * blocos_fii)

print("\n---ESTATÍSTICAS DO FII---")
print(f"Mediana: {locale.currency(mediana_fii, grouping=True)}")
print(f"Desvio padrão: {locale.currency(desvio_fii, grouping=True)}")

print(f"Meta atingida: {meta_atingida}")
print("\n=====================================")
