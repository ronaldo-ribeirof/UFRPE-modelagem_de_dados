# 📊 RESUMO EXECUTIVO - Normalização 3ª Forma Normal

## ✅ O QUE FOI FEITO

Seu dataset foi normalizado de **3 tabelas denormalizadas** para **9 tabelas em 3ª Forma Normal**.

### Números
- **271.888 registros de voos** → organizados em 5 tabelas
- **40.552 registros de hotéis** → organizados em 2 tabelas  
- **1.340 usuários** → com 5 empresas normalizadas
- **312.361 linhas de redundância eliminadas**

---

## 🎯 PASSO A PASSO (Resumido)

### 1️⃣ FLIGHTS - Antes ❌ → Depois ✅

**Problema:** Uma tabela com tudo junto
```
from → to → time → distance → agency → flightType
└─ Dados repetidos múltiplas vezes
```

**Solução:** Separar em 5 tabelas
```
FLIGHTS (transacional)        ROUTES (lookup)
├─ travelCode                 ├─ route_id
├─ userCode                   ├─ from
├─ route_id (FK)              ├─ to
├─ agency_id (FK)             ├─ distance
├─ flight_type_id (FK)        └─ time
└─ price

AGENCIES                      FLIGHT_TYPES
├─ agency_id                  ├─ flight_type_id
└─ agency                     └─ flightType
```

**Benefício:** 70 rotas aparecem UMA VEZ em ROUTES, não 271.888 vezes! 
💾 **Economia: 271.818 linhas de redundância**

---

### 2️⃣ HOTELS - Antes ❌ → Depois ✅

**Problema:** Coluna 'total' que é cálculo (price × days)
```
name → place → price → days → total ❌ (derivado, não deve existir)
```

**Solução:** Separar em 2 tabelas e remover 'total'
```
HOTELS (lookup)               STAYS (transacional)
├─ hotel_id                   ├─ travelCode
├─ name                       ├─ userCode
├─ place                      ├─ hotel_id (FK)
└─ price (preço/noite)        ├─ days
                              └─ date
```

**Benefício:** Dados 'price' aparecem UMA VEZ por hotel
💾 **Economia: 40.543 linhas sem 'total' desnecessário**

---

### 3️⃣ USERS - Antes ❌ → Depois ✅

**Problema:** Nome de empresa repetido
```
code → company ❌ (4You, 4You, 4You, 4You...)
```

**Solução:** Tabela separada de empresas
```
USERS                         COMPANIES
├─ code                       ├─ company_id
├─ company_id (FK)            └─ company
├─ name
├─ gender
└─ age
```

**Benefício:** 5 empresas aparecem UMA VEZ em COMPANIES
💾 **Economia: Elimina duplicação de texto de empresa**

---

## 📁 ARQUIVOS GERADOS

```
dataset_normalized/          ← Novo diretório com dados normalizados
│
├── 🔑 TABELAS DE REFERÊNCIA (Lookup)
│   ├── companies.csv        (5 empresas)
│   ├── routes.csv           (70 rotas)
│   ├── agencies.csv         (3 agências)
│   ├── flight_types.csv     (2 tipos: firstClass, economic)
│   └── hotels.csv           (9 hotéis)
│
└── 📝 TABELAS TRANSACIONAIS
    ├── travels.csv          (135.944 viagens)
    ├── users.csv            (1.340 usuários com company_id)
    ├── flights.csv          (271.888 voos normalizados)
    └── stays.csv            (40.552 hospedagens sem 'total')
```

---

## 📊 BENEFÍCIOS ALCANÇADOS

| Benefício | Impacto |
|-----------|--------|
| **Integridade** | Dados únicos, atualizações em um lugar |
| **Redundância** | 312.361 linhas desnecessárias eliminadas |
| **Manutenção** | Fácil adicionar/modificar rotas, hotéis, agências |
| **Escalabilidade** | Estrutura pronta para crescer (milhões de registros) |
| **Concordância** | Segue padrão de banco de dados da indústria |

