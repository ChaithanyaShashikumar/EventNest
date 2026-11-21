# UML Diagrams (Mermaid)

Paste any block into https://mermaid.live to export a PNG for the report.

## 1. Use Case Diagram
Mermaid has no dedicated use-case diagram, so it is drawn with a flowchart: actors on the sides, use cases in the middle.

```mermaid
flowchart LR
    V([Visitor])
    G([Guest])
    O([Organiser])

    subgraph EventNest
        UC1((Register))
        UC2(("Login / Logout"))
        UC3((Explore events))
        UC4((View wishlist))
        UC5((Reserve gift))
        UC6((Contribute to gift))
        UC7(("Create / Edit / Delete event"))
        UC8(("Add / Edit / Delete gift"))
        UC9((Set priority))
        UC10((Mark gift reserved))
        UC11((View dashboard))
    end

    V --- UC1
    V --- UC3
    V --- UC4
    G --- UC2
    G --- UC5
    G --- UC6
    G --- UC11
    O --- UC2
    O --- UC7
    O --- UC8
    O --- UC9
    O --- UC10
    O --- UC11
```

## 2. Class Diagram
```mermaid
classDiagram
    class User {
        +int id
        +String name
        +String email
        -String password
        +set_password(raw)
        +check_password(raw) bool
    }
    class Event {
        +int id
        +String title
        +String event_type
        +Date date
        +String location
        +String description
        +int created_by
        +stats() dict
        +days_left() int
    }
    class Gift {
        +int id
        +int event_id
        +String gift_name
        +float estimated_price
        +String priority
        +String status
        +int reserved_by
        +raised() float
        +remaining() float
        +percent() int
    }
    class Contribution {
        +int id
        +int gift_id
        +int user_id
        +float amount
        +DateTime created_at
    }
    User "1" --> "0..*" Event : creates
    Event "1" *-- "0..*" Gift : contains
    Gift "1" *-- "0..*" Contribution : receives
    User "1" --> "0..*" Contribution : makes
    User "0..1" --> "0..*" Gift : reserves
```

## 3. Activity Diagram - guest contributes to a gift
```mermaid
flowchart TD
    A([Start]) --> B[Open event page]
    B --> C{Logged in?}
    C -- No --> D[Log in] --> E
    C -- Yes --> E[Choose a gift]
    E --> F{Status is pending?}
    F -- No --> G["Show already-taken message"] --> Z
    F -- Yes --> H[Enter amount]
    H --> I{"Amount valid? (more than 0, within remaining)"}
    I -- No --> J[Show error] --> H
    I -- Yes --> K[Save contribution]
    K --> L{Remaining = 0?}
    L -- Yes --> M[Set status = funded]
    L -- No --> N[Keep status pending]
    M --> O[Update progress bar]
    N --> O
    O --> Z([End])
```

## 4. Sequence Diagram - reserving a gift
```mermaid
sequenceDiagram
    actor Guest
    participant Browser
    participant Flask as gifts.reserve()
    participant DB as SQLite

    Guest->>Browser: Click "Reserve"
    Browser->>Flask: POST /gifts/12/reserve (+CSRF token)
    Flask->>Flask: login_required check
    Flask->>DB: SELECT gift 12
    DB-->>Flask: Gift(status=pending)
    alt guest is the organiser
        Flask-->>Browser: flash "Use Mark reserved"
    else status != pending or has contributions
        Flask-->>Browser: flash "no longer available"
    else
        Flask->>DB: UPDATE status=reserved, reserved_by=guest
        DB-->>Flask: commit OK
        Flask-->>Browser: redirect to event page #gift-12
    end
    Browser-->>Guest: Updated wishlist with toast message
```

## 5. Deployment Diagram
```mermaid
flowchart LR
    Dev[Developer laptop] -- git push --> GH[(GitHub)]
    GH -- webhook / poll --> J[Jenkins]
    J -- pytest --> J
    J -- docker build + push --> DH[(Docker Hub)]
    J -- kubectl apply --> K8s[Kubernetes cluster]
    DH -- image pull --> K8s
    K8s --> Pod[EventNest pod: gunicorn + SQLite on PVC]
    User((Browser)) -- NodePort 30080 --> Pod
```
