```mermaid
stateDiagram-v2
    [*] --> Enviado
    Enviado --> Extraindo_Texto
    Enviado --> Falha
    Falha --> Enviado :[Retentar <= 3]
    Extraindo_Texto --> Fragmentado
    Falha --> Fragmentado :[Retentar <= 3]
    Extraindo_Texto --> Falha
    Falha --> Extraindo_Texto :[Retentar <= 3]
    Fragmentado --> Gerando_embeddings
    Falha --> Gerando_embeddings :[Retentar <= 3]
    Fragmentado --> Falha
    Gerando_embeddings --> Disponível
    Gerando_embeddings --> Falha
    Disponível --> [*]
    Falha --> [*]
```