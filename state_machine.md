# Máquina de Estados

## Código máquina
`011100111001011110110101`

## Diagrama

```mermaid
stateDiagram-v2
    [*] --> A

    A --> B : (0,1)
    A --> C : (1,0)
    B --> D : (0,1)
    B --> A : (1,1)
    C --> B : (0,1)
    C --> D : (1,0)
    D --> D : (0,0)
    D --> C : (1,1)
```

## Tabla de transiciones

| Origen | Entrada | Destino | Output |
|--------|---------|---------|--------|
| A      | 0       | B       | 1      |
| A      | 1       | C       | 0      |
| B      | 0       | D       | 1      |
| B      | 1       | A       | 1      |
| C      | 0       | B       | 1      |
| C      | 1       | D       | 0      |
| D      | 0       | D       | 0      |
| D      | 1       | C       | 1      |
