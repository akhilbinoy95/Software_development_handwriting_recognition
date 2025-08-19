# SoSe-2023-Group-C


## Software Requirement Specification  
-----------------------------


### User Requirement
-------------------------------------------------------------------
1. The system shall consist of login feature.
2. The user shall be able to write numbers on the given input window.
3. The user shall be able to see the digital version of the hand written digits.

4. The software shall be able to identify the written year is a leap year. 
5. The software shall be able to identify the written year as present, future or past.
6. The software shall possess the capability to perform multiple predictions using a single login.
 



### System Requirement and Functional Requirement
------------------

1.1  System shall autenticate the account using unique password and username.

1.3  System shall keep a database for the login informations.

2.1 The system shall accept handwritten using variety of input devices, such as stylus, digital pen, touch screen, or mouse.

3.1 The system should be able to adapt to the user's handwriting style and predict the year based on the training data.

3.2 The user shall get an error message if entered year is not between 1000 and 9999.

4.1 To check leap year, the system have to check whether the year is divisible with 4, 100 and 400 or if the year is divisible with 4 but not with 100 is a leap year.

5.1 The system should subtract the current year with the predicted year, if the answer is negative, the year is in future and if the answer is positive the year is in past and if the answer is 0 then its the current year.

6.1 The software shall provide a single button to clear the handwritten text, facilitating easy rewriting, and it should reset both the handwriting and prediction components entirely.

### Non-Functional Requirement

1.  The final software must run in two operating system : windows, mac

2.  The software must be able recognise the users handwriting with maximum accuracy.

3.  The software GUI should be simple and user friendly.

4.  The software must use external libraries(3rd party API) for the runtime.

5.  The software must use logging.

6.  The software must be developed using object-oriented programming(OOP).


### System Architecture
--------
Architectural design involves a creative endeavor where one creates the structure and layout of a system, ensuring it meets both functional and non-functional requirements. There is no fixed formula for the architectural design process, as it varies based on the specific type of system being developed. The initial phase in the software design process is architectural design. It plays a pivotal role in connecting design and requirements engineering by identifying the primary structural components within a system and establishing their relationships. The result of this process is an architectural model that outlines the system's organization through a set of interconnected components. 

There are three advantages of explicitly designing and documenting software architecture:

Facilitating Stakeholder Communication: The architectural design serves as a high-level representation of the system, enabling productive discussions among various stakeholders.

Enabling System Analysis: By explicitly defining the system architecture during the early stages of development, it necessitates analytical assessment. Architectural decisions significantly impact critical requirements, such as performance, reliability, and maintainability.

Promoting Large-Scale Reuse: An architectural model offers a concise and manageable description of the system's organization and component interactions. This uniformity in system architecture allows for extensive software reuse, particularly in scenarios like product-line architectures, where the same architecture supports multiple related systems.



Following is the Architectural design for the program :

![](./Pictures/System%20Architecture.png)

* The training dataset is derived from the MNIST dataset, which serves as the primary source for the training data.

### UML (Unified Modeling Language)
--------------------
The Unified modeling language, UML is a general purpose modelling language to specify visualise and construct a software. UML allows us to represent diverse facets of a software system, such as requirements, data structures, data flows, and information flows, all within a unified framework employing object-oriented principles. With UML, teams can collaborate efficiently, ensuring a shared understanding of the system's architecture and facilitating smoother development and maintenance processes. 

#### 1. Class Diagram

![Class diagram for whole program](UML/ClassDig.PNG)
*Class diagram for whole program*



#### 2. State Diagram

![State Diagram for whole program](UML/State_diagram__1_.jpeg)

#### 3. Use Case Diagram

![Use Case diagram](UML/UseCaseDia.jpeg)

#### 4. Sequence diagram

![Sequence diagram](UML/sequence_diagram.png)


#### 5. Activity diagram

![Activity diagram](UML/ActivityDiagramLeap_-_Activity_diagram.jpeg)
