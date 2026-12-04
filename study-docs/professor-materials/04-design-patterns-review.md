# Design Patterns Review (교수 제공 PDF, 원문 요약)

원문: study-docs/not-markdown/Design Patterns Review.pdf (작업 자료, 보고서 본문 아님)

## 0. 읽기 전 메모

- 슬라이드 형식 자료이며 총 38쪽 내외이다. 원문 텍스트에 쪽 번호가 찍힌 쪽은 6~14, 23, 26~30, 34, 35쪽이다. 나머지 쪽 번호는 순서로 센 값이라 "(추정)"으로 표시한다.
- 슬라이드의 UML 그림(클래스 다이어그램)은 텍스트로 추출되지 않았다. 그림에 붙은 글자(라벨)만 남아 있고, 그림 자체의 구조 내용은 이 노트에 없다. 해당 위치는 "그림 있음(내용 추출 안 됨)"으로 적는다.
- 자료에는 평가 기준, 체크리스트, 검토 질문(review questions)에 해당하는 문구가 따로 없다. 제목의 "Review"는 패턴 복습을 뜻하는 구성이다(자료 목차: Category of GOF Patterns / Hierarchy of Pattern Knowledge / Design Principles / Pattern Reviews).

## 1. 목차 (p.2, 추정)

- Category of GOF Patterns
- Hierarchy of Pattern Knowledge
- Design Principles
- Pattern Reviews

## 2. Category of GoF Design Patterns (p.3, 추정)

정의 문구: "A solution to a problem in a context"

분류 표 (Purpose x Scope):

| 구분 | Creational | Structural | Behavioral |
|---|---|---|---|
| Purpose 설명 | Defer object creation to another class or object | Describe ways to assemble objects | Address problems of assigning responsibilities |
| Scope = Class | Factory Method | Adapter (class 버전) | Interpreter, Template (Method) |
| Scope = Object | Abstract Factory, Builder, Prototype, Singleton | Adapter, Bridge, Composite, Decorator, Facade, Flyweight, Proxy | CoR, Command, Iterator, Mediator, Memento, Observer, State, Strategy, Visitor |

- 위 표는 원문의 격자형 표가 텍스트로 풀려 나온 것이다. 각 패턴이 Class/Object 중 어느 행에 속하는지는 원문 배치 순서(Class 행에 Factory Method, Adapter, Interpreter, Template가 위쪽에, Object 행에 나머지가 아래쪽에)를 따랐다. 이 쪽이 38쪽에 한 번 더 반복된다.
- 패턴 이름 전체 목록(원문 표기):
  - Creational: Factory Method, Abstract Factory, Builder, Prototype, Singleton
  - Structural: Adapter, Bridge, Composite, Decorator, Facade(원문 "Fa?ade"), Flyweight, Proxy
  - Behavioral: Interpreter, Template, CoR, Command, Iterator, Mediator, Memento, Observer, State, Strategy, Visitor

## 3. Hierarchy of Pattern Knowledge (p.4~5, 추정)

두 쪽으로 나뉘며, 지식의 계층을 아래에서 위로 쌓은 그림이다.

p.4: 계층 (위에서 아래)
- Design Pattern: "?" (비어 있는 질문 상태)
- OO Principles
- OO Basics: Abstraction, Encapsulation, Polymorphism, Inheritance
- 설명 문구: "defines a family of algorithms, encapsulates each one, and makes them interchangeable. ?  lets the algorithm vary independently from clients using it" (패턴 이름이 "?"로 가려진 퀴즈 형태)

p.5: 같은 계층에 답을 채운 쪽
- Design Pattern: **Strategy pattern**
- 설명 문구: "defines a family of algorithms, encapsulates each one, and makes them interchangeable. Strategy lets the algorithm vary independently from clients using it"
- OO Principles에 해당하는 항목:
  - Encapsulate what varies
  - Favor composition over inheritance
  - Program to interface, not implementations
- OO Basics: Abstraction, Encapsulation, Polymorphism, Inheritance

요점: 패턴(Strategy) - OO 원칙 - OO 기초 개념의 3단 계층으로 패턴의 지식 구조를 설명한다.

## 4. Designing for Change: Patterns (p.6)

- "Design patterns help to ensure that a system can change in specific ways" (시스템이 특정한 방식으로 바뀔 수 있게 보장하도록 돕는다. 원문은 "easier to change"를 함께 적었다.)
- 예제 3개:
  1. Example 1: Strategy Pattern
     - Duck problem
     - Quack Behavior & Fly Behavior
  2. Example 2: State Pattern
     - Gumball machine problem
     - Winner State
  3. Example 3: Decorator Pattern
     - Coffee shop
     - Condiments

## 5. Design for Change: Example of Strategy Pattern (p.7)

- 그림 있음(내용 추출 안 됨). 라벨만 남음: "composition", "Encapsulating flying behavior", "Encapsulating quacking behavior", "Client".
- 요지: Duck이 날기 행동(fly)과 울기 행동(quack)을 각각 별도 객체로 캡슐화해 composition으로 가진다. Client는 이 행동 객체를 사용한다.

## 6. 변경 원인별 패턴 정리 (Design for Change 목록, p.8~14)

각 쪽은 "변경을 어렵게 만드는 상황 -> 그 상황에 쓸 패턴"의 형식이다.

### 6.1 Creating an Object by Specifying a Class Explicitly (p.8)
- 문제: 클래스를 명시해 객체를 만드는 것은 "complicates future changes" (이후 변경을 복잡하게 한다).
- 해당 패턴: Abstract Factory, Factory Method, Prototype, Builder
- 그림 있음(내용 추출 안 됨): Abstract Factory pattern, Factory Method pattern

### 6.2 Dependence on Hardware and Software Platform (p.9)
- 문제:
  - harder to port to other platforms
  - harder to keep it up to date on its native platform
- 해당 패턴: Bridge, Abstract Factory
- 그림 있음(내용 추출 안 됨): Bridge pattern, Abstract Factory pattern

### 6.3 Algorithmic Dependencies (p.10~11)
- p.10:
  - 문제: "algorithm changes -> object changes". 즉 알고리즘이 바뀌면 그 알고리즘을 쓰는 객체가 바뀐다.
  - 원칙: "algorithm that are likely to change should be isolated" (바뀔 가능성이 큰 알고리즘은 분리해야 한다).
  - 해당 패턴: Builder, Iterator, Strategy, Template Method, Visitor
  - 그림 있음(내용 추출 안 됨): Builder pattern, Iterator pattern
- p.11:
  - 그림 있음(내용 추출 안 됨): Strategy pattern, Template Methods pattern

### 6.4 Extending Functionality by Subclassing (p.12)
- 문제: "subclassing can lead to explosion of subclasses" (서브클래싱은 서브클래스 폭증을 부른다).
- 대안: "object composition and delegation provide flexible alternatives"
- 해당 패턴: Bridge, Composite, Decorator, Strategy
- 그림 있음(내용 추출 안 됨): Composite pattern, Decorator pattern

### 6.5 Inability to Alter Classes Conveniently (p.13)
- 상황: 편하게 수정할 수 없는 클래스를 바꿔야 할 때. 사유 두 가지:
  - no source code
  - any change would require modifying lots of existing subclasses
- 해당 패턴: Adapter, Decorator
- 그림 있음(내용 추출 안 됨): Object Adapter, Decorator pattern

### 6.6 Encapsulating Variations (p.14)
- 원칙: 자주 바뀌는 측면(aspect)을 캡슐화한다. 패턴별로 캡슐화하는 대상:
  - Strategy: algorithms
  - State: state-dependent behaviors
  - Mediator: protocols between objects
  - Iterator: the way you access and traverse components of aggregate object
- 위 패턴들에 나타나는 두 종류의 객체:
  - 변하는 측면을 캡슐화하는 새 객체(new object(s) that encapsulate the aspect)
  - 그 새 객체를 사용하는 기존 객체(existing object(s) that use the new ones)
  - 새 객체의 기능은 기존 객체의 일부였던 것이다(functionality of new objects was integral part of the existing objects).
    - 예) Strategy와 State의 코드는 원래 Context 클래스에 있었다.
- 모든 객체 행위 패턴이 이런 것은 아니다(Not all object behavioral patterns like this).
  - 예) COR(Chain of Responsibility): 모든 객체가 이미 시스템에 존재한다.
- 그림 있음(내용 추출 안 됨): Strategy pattern, Chain of Responsibility (COR) pattern

## 7. Creational Patterns (p.15~21)

### 7.1 개요 (p.15)
- "Defer object creation to another class or object"
- 목록: Factory Method, Abstract Factory, Builder, Singleton

### 7.2 Factory Patterns (p.16)
- 목적: "To delegate or defer the responsibility of object instantiation to another object or class"
- Factory Method
  - "Define an interface for creating an object, but let subclasses decide which class to instantiate."
  - "Factory Method lets a class defer instantiation to the subclasses"
  - "Factory Method pattern uses inheritance"
- Abstract Factory
  - "Provide an interface for creating families of related or dependent objects without specifying their concrete classes"
  - "Abstract Factory pattern uses composition and delegation"

### 7.3 Factory Method Pattern (p.17)
- "Defines an interface for creating an object, but lets subclasses decide which class to instantiate."
- "Factory Method lets a class defer instantiation to subclasses."
- 그림 있음(내용 추출 안 됨).

### 7.4 Applying Factory Method Pattern (p.18)
코드 예(Java). 구조는 다음과 같다.
- `TemplateClient`(abstract): `queryDatabase(String queryString)` 메서드가 `createDatabase()`로 `Database db`를 얻고, `checkQueryIsValid(queryString)`을 호출한 뒤 `db.find(queryString)`을 반환한다. `createDatabase()`는 `protected abstract Database createDatabase()`로 선언된 factory method이다.
- `AlphaClient extends TemplateClient`: `createDatabase()`가 `new AlphaDatabase()`를 반환한다.
- `DeltaClient extends TemplateClient`: `createDatabase()`가 `new DeltaDatabase()`를 반환한다.
- 요점: 생성할 구체 클래스(AlphaDatabase / DeltaDatabase)는 서브클래스가 정하고, 상위 클래스는 생성 결과를 사용하는 흐름만 가진다.

### 7.5 Abstract Factory Pattern (p.19, 추정)
- 그림 있음(내용 추출 안 됨).

### 7.6 Applying Abstract Factory Pattern (p.20, 추정)
- 코드 비교:
  - not flexible: `Button b = new MotifButton();`
  - better: `Button b = guiFactory.createButton();`

### 7.7 Builder Pattern (p.21, 추정)
- 그림 있음(내용 추출 안 됨).
- 역할 설명:
  - Director knows what parts are needed for the final product
  - Concrete builder knows how to produce the part and add it to the final product

## 8. Structural Patterns (p.22~30)

### 8.1 개요 (p.22, 추정)
- "Describe ways to assemble objects"
- 목록: Adapter, Bridge, Composite, Decorator

### 8.2 Adapter Pattern (p.23)
- 종류: Class Adapter, Object Adapter
- 그림 있음(내용 추출 안 됨).

### 8.3 Bridge Pattern (p.24, 추정)
- 그림 있음(내용 추출 안 됨).

### 8.4 Applying Bridge Pattern (p.25~26)
- 그림 있음(내용 추출 안 됨): "Shape Abstraction", "Drawing Implementation".
- 설계 원칙:
  - Find what varies and encapsulate it
  - Favor object composition over class inheritance
    - 대상 변이: 개념의 추상화(abstractions of a concept)가 달라지는 변이와, 그 개념을 구현하는 방식(how these concepts are implemented)이 달라지는 변이.

### 8.5 Window Implementation Code Sample (p.27)
- `Rectangle extends Glyph`: `draw(Window w)`가 `w.drawRect(x0,y0,x1,y1)`을 호출한다.
- `Window`: `drawRect(...)`가 `imp.drawRect(...)`로 위임(delegate)한다. `imp`는 구현 객체이다.
- `XWindowImp extends WindowImp`: `drawRect(...)`가 X 윈도 시스템 호출 `XDrawRectangle(display, windowId, graphics, x,y,w,h)`를 수행한다.
- 요점: 추상화 쪽(Glyph/Rectangle/Window)과 구현 쪽(WindowImp/XWindowImp)이 별도 계층이며, 추상화가 구현에 위임한다.

### 8.6 Configuring `imp' (p.28)
- `WindowSystemFactory`(abstract): `createWindowImp()`, `createColorImp()` 등의 abstract 메서드.
- `XWindowSystemFactory extends WindowSystemFactory`: `createWindowImp()`가 `new XWindowImp()`를 반환한다.
- `Window`의 생성자: `imp = windowSystemFactory.createWindowImp();`
- 원문 주석: `windowSystemFactory`는 "well-known object"이다.
- 요점: Bridge의 구현 객체(imp)를 Abstract Factory로 설정한다.

### 8.7 Composite Pattern (p.29)
- "Compose objects into tree structures to represent part-whole hierarchies."
- "Lets clients treat individual objects and compositions of objects uniformly."
- 그림 있음(내용 추출 안 됨).

### 8.8 Decorator Pattern (p.30)
- "Attaches additional responsibilities to an object dynamically"
- "Provides a flexible alternative to subclassing for extending functionality."
- 그림 있음(내용 추출 안 됨).

## 9. Behavioral Patterns (p.31~36)

### 9.1 개요 (p.31, 추정)
- "Address problems of assigning responsibilities"
- 목록: Template Method, Iterator, Mediator, Observer, State, Strategy

### 9.2 Template Method Pattern (p.32, 추정)
- "Encapsulates an algorithm by creating a template for it."
- "Defines the skeleton of an algorithm as a set of steps."

### 9.3 Iterator Pattern (p.33, 추정)
- "Provides a way to access the elements of an aggregate object sequentially without exposing its underlying representation."

### 9.4 Mediator Pattern (p.34)
- encapsulates communication between objects
- centralizes communications
- maintains a communication constraint in the mediator
- (-) mediators are hardly ever reusable
- (+) easier to understand the flow of communication

### 9.5 Observer Pattern (p.35)
- distributes communication by introducing Observer and Subject objects
- observer and subject cooperate to maintain a constraint
- (+) easier to make reusable observers and subjects
- (-) difficult to understand the flow of communication

### 9.6 Strategy vs State (p.36, 추정)
- Strategy: "Defines a set of encapsulated algorithms that can be swapped to carry out a specific behavior."
- State: "Ties object circumstances to its behavior, allowing the object to behave in different ways based upon its internal state."
- 원문에서 어느 설명이 어느 패턴인지는 그림의 배치로 표시되어 있으나, 텍스트상 순서(알고리즘 교체 설명 -> 상태 기반 행동 설명)와 패턴 이름 순서(Strategy vs State)가 대응한다.

### 9.7 Mediator와 Observer 비교 (p.34~35의 내용을 나란히 정리)

| 항목 | Mediator | Observer |
|---|---|---|
| 통신 방식 | encapsulates communication between objects, centralizes communications | distributes communication by introducing Observer and Subject objects |
| 제약 유지 | maintains a communication constraint in the mediator | observer and subject cooperate to maintain a constraint |
| 장점(+) | easier to understand the flow of communication | easier to make reusable observers and subjects |
| 단점(-) | mediators are hardly ever reusable | difficult to understand the flow of communication |

## 10. R.C. Martin's Software design principles (SOLID) (p.37, 추정)

- The Single-Responsibility Principle (SRP): A class should have one, and only one, reason to change
- The Open-Closed Principle (OCP): Open for extension but closed for modification
- The Liskov Substitution Principle (LSP): Subtypes must be substitutable for their base types
- The Interface Segregation Principle (ISP): Clients should not be forced to depend on methods they do not use
- The Dependency Inversion Principle (DIP): Depend on abstractions. Do not depend on concrete classes

## 11. GoF Design Patterns (p.38, 추정)

- 2절과 같은 Purpose x Scope 분류 표를 마지막 쪽에서 다시 보여 준다(Creational / Structural / Behavioral 및 패턴 목록 동일).

## 12. 자료가 언급한 원칙 문구 모음 (원문 그대로)

- Encapsulate what varies (p.5, p.25 "Find what varies and encapsulate it")
- Favor composition over inheritance (p.5), Favor object composition over class inheritance (p.25)
- Program to interface, not implementations (p.5)
- algorithm that are likely to change should be isolated (p.10)
- object composition and delegation provide flexible alternatives (p.12)
- Factory Method pattern uses inheritance / Abstract Factory pattern uses composition and delegation (p.16)

## 13. 자료가 언급한 패턴별 "변경 대응" 매핑 (6절 요약)

| 변경을 어렵게 만드는 요인 | 패턴 |
|---|---|
| 클래스를 명시해 객체 생성 | Abstract Factory, Factory Method, Prototype, Builder |
| 하드웨어/소프트웨어 플랫폼 의존 | Bridge, Abstract Factory |
| 알고리즘 의존 | Builder, Iterator, Strategy, Template Method, Visitor |
| 서브클래싱으로 기능 확장 | Bridge, Composite, Decorator, Strategy |
| 편하게 수정할 수 없는 클래스 | Adapter, Decorator |
| 자주 바뀌는 측면의 캡슐화 | Strategy(algorithms), State(state-dependent behaviors), Mediator(protocols between objects), Iterator(access and traverse) |

## 14. 원문에서 다루지 않은 것

- 패턴별 Participants(참여자) 상세, Consequences 표, Known Uses는 텍스트로 나와 있지 않다(그림에만 있을 가능성이 있으나 추출 불가).
- 평가 기준, 점수 기준, review question, 체크리스트 항목은 없다.
- Command, Memento, Visitor, Prototype, Singleton, Facade, Flyweight, Proxy, Interpreter, CoR는 분류 표와 일부 목록에만 이름이 나오고 개별 설명 쪽은 없다(Visitor, Prototype은 6절 목록에서, CoR는 p.14에서 언급).
