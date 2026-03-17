# 📊 Normalização de Dados - UFRPE

## 🎯 O Projeto

Transformação de um dataset denormalizado (3 tabelas) em **9 tabelas em 3ª Forma Normal (3NF)**, eliminando redundâncias e garantindo integridade de dados.

---

## 📋 ANTES vs. DEPOIS

### ❌ ANTES: Estrutura Denormalizada (3 tabelas)

| Arquivo | Problema |
|---------|----------|
| **flights.csv** | Tudo junto: rotas, agências e tipos de voo repetidos 271.888 vezes |
| **hotels.csv** | Coluna 'total' é cálculo (price × days) - não deve existir |
| **users.csv** | Dados de empresa repetidos para cada usuário |

**Problema Principal:** ❌ Redundância massiva e inconsistências

---

### ✅ DEPOIS: 3ª Forma Normal (9 tabelas)

```
FLIGHTS (271.888 registros)
├── flights.csv (transacional)
├── routes.csv (70 rotas únicas - antes: 271.888)
├── agencies.csv (5 agências únicas)
├── flight_types.csv (tipos de voo únicos)
└── travels.csv (viagens dos usuários)

HOTELS (40.552 registros)
├── hotels.csv (sem coluna 'total')
├── stays.csv (hospedagens normalizadas)
└── companies.csv (5 empresas únicas)

USERS (1.340 usuários)
└── users.csv (sem redundância de dados)
```

**Benefício Principal:** ✅ **312.361 linhas de redundância eliminadas!**

---

## 🔑 Regras da 3ª Forma Normal

### 1️⃣ **1NF** - Atributos Atômicos
Cada campo contém um único valor (sem listas ou dados compostos)

### 2️⃣ **2NF** - Remover Dependências Parciais
Toda coluna não-chave depende da CHAVE INTEIRA, não de parte dela

### 3️⃣ **3NF** - Remover Dependências Transitivas
Nenhuma coluna não-chave depende de outra coluna não-chave

**Exemplo:**
```
❌ ERRADO: flights → (flight_type, flightType, agency, agency_name)
   Coluna 'flightType' depende de 'flight_type_id', não da chave

✅ CERTO: Separar em duas tabelas
   flights (id, flight_type_id)
   flight_types (flight_type_id, flightType)
```

---

## 🚀 Como Rodar

### Requisitos
- Python 3.8+
- Bibliotecas: `pandas`

### Passos

1. **Ativar virtualenv** (se estiver no PowerShell Windows):
   ```powershell
   & .venv\Scripts\Activate.ps1
   ```

2. **Instalar dependências** (primeira vez):
   ```bash
   pip install pandas
   ```

3. **Rodar a normalização**:
   ```bash
   python normalize_to_3nf.py
   ```
   - Lê os arquivos em `dataset/`
   - Normaliza conforme 3NF
   - Gera os arquivos em `dataset_normalized/`

## 📂 Estrutura

```
dataset/                    → Dados originais (denormalizados)
dataset_normalized/         → Dados normalizados em 3NF
normalize_to_3nf.py        → Script de normalização
```
