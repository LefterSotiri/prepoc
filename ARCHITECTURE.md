# ARCHITECTURE

### The architecture of the optimal usage is as follows.

```mermaid
flowchart TD
    A((Input the Dataset)) --- B{{Data Description}}
    B --- C[Handling Null Values]
    C --- D[Encoding Categorical Data]
    D --- E[Feature Scaling]
    E --- F(Download the Dataset)

    classDef root fill:#8B0000,stroke:#8B0000,color:#fff
    classDef step fill:#000,stroke:#000,color:#fff
    class A root
    class B,C,D,E,F step

    linkStyle 0 stroke:#000,stroke-width:10px
    linkStyle 1 stroke:#000,stroke-width:6px
    linkStyle 2,3,4 stroke:#000,stroke-width:3px
```

**_The order is not necessary of course but it is recommended._**
