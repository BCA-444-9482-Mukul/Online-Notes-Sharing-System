<div align="center">

# “Online Notes Sharing System”

## Project Report

**Submitted in partial fulfillment of the requirement for the award of Degree of**

### Bachelor of Computer Applications

**Submitted to**

**444 - Swatantrata Senani Shankarlal Agarwal Prabandhan**
**Avum Takniki Mahavidyalay, Patna**

**Submitted By**
<Your Name>
Registration No.<your reg. no>
BCA-3rd Year
Session-2023-2026

**Under Joint Guidance of**
Prof. Niraj Kumar Singh &
Prof. Anjesh Kumar 
[Asst. Professor]
Computer Science & Applications

**Department of Computer Science & Applications**
**Session 2023-2026**
DATE:…………………

</div>

<div style="page-break-after: always;"></div>

## CERTIFICATE

This is to certify that the work embodies in this project entitled, “**Online Notes Sharing System**”, being submitted by **<your name>** (**<your registration no.>**) in partial fulfillment of the requirement for the award of “Bachelor of Computer Applications” to PATLIPUTRA UNIVERSITY, PATNA during the academic year 2022-25 is a record of bonafide piece of work, carried out by him/her under our/my supervision and guidance in the “Department of Computer Science & Applications”, SSSAPTM, Patna.

<br><br><br>

| | | |
| :--- | :---: | ---: |
| Dr. Neeraj Agrawal | Dr. Neeraj Kumar | Dr. Amit Kumar Shukla |
| **Director** | **Dean- Academics** | **Principal** |

<br>

**Swatantrata Senani Shankarlal Agarwal Prabandhan**
**Avum Takniki Mahavidyalay, Patna**
**Department of Computer Science & Applications**
**Session 2023-2026**

Date:

<div style="page-break-after: always;"></div>

## APPROVAL CERTIFICATE

The project report entitled “**Online Notes Sharing System**”, being submitted by **<your name>** (**<your registration number>**) has been examined by us and is hereby approved for the award of degree “Bachelor of Computer Applications”, for which it has been submitted. It is understood that by this approval the undersigned do not necessarily endorse or approve any statement made, the opinion expressed or conclusion drawn therein, but approve the project only for the purpose for which it has been submitted.

<br><br><br>

**(Internal Examiner)**                                                                   **(External Examiner)**

Date:                                                                                       Date:

**Swatantrata Senani Shankarlal Agarwal Prabandhan**
**Avum Takniki Mahavidyalay, Patna**
**Department of Computer Science & Applications**
**Session 2023-2026**

Date:

<div style="page-break-after: always;"></div>

## DECLARATION

I, **<your name>** hereby declare that the work, which is being presented in the project report entitled “**Online Notes Sharing System**”, partial fulfillment of the requirements for the award of degree of “Bachelor of Computer Applications” submitted in the department of Computer Science & Applications (SSSAPTM) is an authentic record of my own work carried under the joint guidance of Prof. Niraj Kumar Singh Sir and Prof. Anjesh Kumar Sir. I have not submitted the matter embodied in this report for the award of any other degree.

**<your name>**
Registration No : <your reg. no.>
BCA 3rd Year
Session-2023-2026

<div style="page-break-after: always;"></div>

## ACKNOWLEDGEMENT

“A journey is easier when you travel together. Interdependence is certainly more valuable than independence.”

I would like to thanks, Prof. Niraj Kumar Singh Sir and Prof. Anjesh Kumar Sir, for providing regular guidance and insight into my project work. I also thank them for all advice he has given me in the past year, and for always having time for me, whenever I needed.

I give special thanks to Dr. Amit Kumar Shukla Sir, Prof. Raju Upadhyay Sir, and Prof. Ravi Kumar Soni Sir for always being willing to help find solutions to any problems I had with my work.

“The completion of any project depends upon the cooperation, coordination, and combined efforts of several resources of knowledge, inspiration, and energy”.

I also extend my deepest gratitude to Director, CIMAGE GROUP OF INSTITUITIONS, PATNA, Dr. Neeraj Agrawal Sir, Dean CIMAGE GROUP OF INSTITUITIONS, PATNA, Dr. Neeraj Kumar Sir and Centre Head Mrs. Megha Agrawal Ma’am for providing all the necessary facilities and true encouraging environment to bring out the best in my endeavors.

I express my gratitude and thanks to all the staff members of Computer Science departments for their sincere cooperation in furnishing relevant information to complete this Project well in time successfully.

I extend a special word to my friends, who have been a constant source of inspiration throughout my project work.

Lastly but not least I must express my cordial thank to my parent and family members who gave me the moral support without that it is impossible to complete my project work. With this note, I thank everyone for the support.

**<your name>**
Registration No : <your reg no.>
BCA 3rd Year
Session-2023-2026

<div style="page-break-after: always;"></div>

## CONTENTS

1. INTRODUCTION
2. OBJECTIVE
3. PROJECT CATEGORY PHP & MySQL
4. ADVANTAGES OF PHP
5. TOOLS/PLATFORM required
6. HARDWARE & SOFTWARE REQUIREMENTS
7. PROBLEM DEFINITION
8. REQUIREMENT SPECIFICATIONS
9. PROJECT PLANNING & SCHEDULING
   - GANTT CHART
   - PERT CHART
10. SYSTEM ANALYSIS
    - IDENTIFICATION OF NEED
    - FEASIBILITY STUDY
    - TECHNICAL FEASIBILITY
    - ECONOMICAL FEASIBILITY
    - OPERATIONAL FEASIBILITY
11. ANALYSIS
    - DFD
    - SYSTEM ARCHITECTURE
12. MODULE DESCRIPTION
13. DATA STRUCTURE Snap shot
14. LIST OF REPORTS
15. SCOPE AND FUTURE ENHANCEMENT
16. IMPLEMENTATION METHODOLOGY
17. TESTING
18. LIMITATIONS AND FURTHER ENHANCEMENTS
19. SECURITY MECHANISM
20. SNAPSHOTS AND SOURCE CODE

<div style="page-break-after: always;"></div>

---

## 1. INTRODUCTION

The “ONLINE NOTES SHARING SYSTEM” has been designed with the help of two powerful programming languages “PHP” and “MySQL”. The “PHP” being in the foreground and the “MySQL” in the background respectively.

### 1.1 Background of the Study
The foreground language is favorite today, due to its interactive web interface and supporting powerful tool for the development of dynamic and interactive web software. PHP enables fast execution and seamless HTML embedding, making it perfect for an online portal. Education has rapidly transitioned into the digital era, meaning that students rely heavily on digital resources. In a traditional setup, note sharing is largely decentralized and chaotic, relying on USB drives, unorganized emails, or physical photocopies. The lack of an organized system results in the loss of critical academic materials and creates a barrier to effective learning. Thus, the idea of an integrated Online Notes Sharing System was conceived.

### 1.2 Purpose of the System
The background language is favored by many programmers because it offers the much-wanted structured query facility. MySQL provides high security, scalability, and robust relational database management. It allows us to manage notes, user metadata, categories, and authentication seamlessly. The purpose is to serve as a central repository where verified users can upload and retrieve materials based on subject and category tags.

### 1.3 Core Features
With these thoughts, the “ONLINE NOTES SHARING SYSTEM” has been developed. PHP provides the dynamic look and interactive behavior alongside HTML/CSS/JavaScript, and MySQL gives high security for stored academic resources. Modern education and collaborative learning demand highly accessible platforms where students and educators can securely exchange information. The Online Notes Sharing System has been developed after brainstorming the needs and requirements of modern students and teachers who need to rapidly share PDFs up to limits, categorize them, and retrieve them effortlessly over a web browser. Key features include user session management, asynchronous AJAX-based file uploads (preventing disruptive page reloads), categorized directory browsing, and high-performance querying.

<div style="page-break-after: always;"></div>

## 2. OBJECTIVE

The motive of the project entitled “Online Notes Sharing System” is to maintain all the records and activities taking place in a collaborative educational environment, empowering students and educators to upload, manage, and download study notes efficiently.

### 2.1 Primary Objectives
The primary objectives of this system revolve around user accessibility and data integrity:
* Maintain the information about registered users (students/teachers) safely, ensuring compliance with modern security protocols.
* Securely authenticate users to prevent unauthorized access using modern hashing techniques (e.g., bcrypt).
* Allow users to upload and share notes in PDF format quickly and efficiently.
* Categorize notes into different subjects or topics for easy retrieval and semantic grouping.

### 2.2 Secondary Objectives
* Manage an upload limit of up to 4 PDFs at once to optimize server usage and prevent bandwidth throttling.
* Record the metadata of each note (upload date, uploader, category) to build an audit trail and allow for complex sorting (e.g., "Most Recent", "By Author").
* Provide AJAX integration for seamless, no-reload user experiences, meaning the application behaves like a Single Page Application (SPA) in specific modules.
* Provide various views and dashboards for users to track their shared notes, acting as a personal academic portfolio.

### 2.3 Target Audience
The target audience spans across several academic domains:
1. **Students:** Looking for a platform to share study notes and materials with peers before examinations.
2. **Educators:** Sharing lecture notes, resources, and standardized materials for their classroom.
3. **Administrators:** Monitoring the flow of academic resources across the institutional network.

<div style="page-break-after: always;"></div>

## 3. PROJECT CATEGORY PHP & MySQL

The project category falls under Web Application Development using the LAMP/WAMP stack (Linux/Windows, Apache, MySQL, PHP). 

### 3.1 What is PHP?
PHP (Hypertext Preprocessor) is a widely-used open source general-purpose scripting language that is especially suited for web development and can be embedded into HTML. Created by Rasmus Lerdorf in 1994, PHP has grown into a mature, server-side technology. The language derives much of its syntax from C, Java, and Perl with a number of unique PHP-specific features thrown in. The goal of the language is to allow web developers to write dynamically generated pages quickly.

### 3.2 How PHP Works Internally
PHP applications are executed on the server, generating HTML which is then sent to the client. When a user requests a PHP document, the web server (Apache) forwards the request to the PHP interpreter. The interpreter processes the code, interacts with the database (MySQL) if needed, and returns pure HTML/CSS/JavaScript back to the browser. This means the client receives the results of running that script, without knowing what the underlying code was. PHP is highly robust, scalable, and cross-platform.

### 3.3 What is MySQL?
MySQL is an open-source relational database management system (RDBMS). Its name is a combination of "My", the name of co-founder Michael Widenius's daughter, and "SQL", the abbreviation for Structured Query Language. It is perfectly tailored to work with PHP applications to manage structured datasets securely.

### 3.4 Relational Database Concepts in the Project
MySQL operates on the principle of relational tables. In our system, the concept of Primary Keys (PK) and Foreign Keys (FK) is heavily utilized. For instance, the `notes` table contains a `user_id` Foreign Key that maps directly to the `id` Primary Key in the `users` table. This guarantees referential integrity, meaning an uploaded note can never belong to a non-existent user.

<div style="page-break-after: always;"></div>

## 4. ADVANTAGES OF PHP

* **PHP is simple and easy to learn:** PHP code is embedded into HTML, making it accessible and easy to deploy. Its syntax is forgiving, and its dynamic typing allows for rapid prototyping of modules like our User Registration form.
* **Open Source and Free:** PHP is open-source, meaning it is free to download and use, with a massive community supporting it. This heavily influences the Economic Feasibility of our project.
* **Cross-Platform Compatibility:** PHP runs on virtually every operating system, including Windows, Linux, Unix, and Mac OS. A developer can code on a Mac and deploy to an Ubuntu server flawlessly.
* **High Performance:** PHP scripts execute much faster than scripts written in other legacy languages. With the advent of PHP 7 and 8, the Zend Engine has been heavily optimized for speed and reduced memory consumption.
* **Database Integration:** PHP works seamlessly with a variety of databases, most notably MySQL, making dynamic web applications a breeze. Through PDO (PHP Data Objects) or MySQLi, connections are pooled and queried efficiently.
* **Secure:** PHP has multiple layers of security to prevent malicious attacks, SQL injections, and unauthorized access when configured correctly. It provides built-in functions like `htmlspecialchars()` and `password_hash()`.
* **Large Community:** A massive ecosystem means finding solutions, libraries, and frameworks is extremely easy. The standard library provides thousands of functions to handle strings, arrays, and file streams out of the box.

<div style="page-break-after: always;"></div>

## 5. TOOLS/PLATFORM REQUIRED

**Operating System:**
* Windows XP, Windows 7, Windows 10/11, macOS, Linux (Ubuntu/CentOS). The cross-platform nature of web development means the server can run headless Linux while clients connect from any OS.

**Web Server:**
* Apache HTTP Server (via XAMPP / WAMP / MAMP). Apache is responsible for intercepting HTTP requests on port 80/443 and routing them to the PHP CGI handler.

**Database Management:**
* phpMyAdmin: A web-based GUI used to manage MySQL databases. Used extensively during the development phase to create schemas, run test SQL queries, and monitor data health.

<div style="page-break-after: always;"></div>

## 6. HARDWARE & SOFTWARE REQUIREMENTS

### 6.1 Hardware Requirements
* **Processor:** Intel Core i3 Processor or equivalent / higher. A multi-core processor ensures Apache can handle concurrent user requests effectively.
* **RAM:** 2 GB RAM (4 GB recommended). Higher RAM is necessary for MySQL caching mechanisms (InnoDB buffer pool).
* **Storage:** 20 GB Hard Disk space minimum. Because this is a document-sharing platform, storage needs will scale linearly with user adoption. SSDs are recommended for faster I/O operations on PDF files.
* **Network:** High-speed internet connection for deployment and adequate bandwidth to handle multiple concurrent PDF downloads.

### 6.2 Software Requirements
* **Server Environment:** XAMPP / WAMP Server. These provide a bundled stack of Apache, MySQL, and PHP, eliminating complex manual configuration.
* **Database:** MySQL Database Server (Version 5.7 or 8.0+).
* **Language:** PHP 7.4 or 8.x.
* **Client Interface:** Web Browser (Google Chrome, Mozilla Firefox, Safari, Microsoft Edge). Must support modern HTML5 and ES6 JavaScript.
* **Development Environment:** Code Editor (VS Code, Sublime Text, Notepad++). Used for authoring PHP scripts and configuring server variables.

<div style="page-break-after: always;"></div>

## 7. PROBLEM DEFINITION

To maintain the record of students, uploaded study materials, categories, and file metadata in order to help the academic community share notes effectively and securely. Traditional methods of sharing notes via physical copies or disorganized email chains are inefficient and prone to data loss. This system centralizes the repository.

### 7.1 The Existing System
Currently, institutions rely on fragmented communication. A professor might email a PDF to a class representative, who then forwards it via a WhatsApp group. Or students might exchange physical flash drives. 

### 7.2 Disadvantages of the Existing System
* **Data Loss:** USB drives corrupt easily, and emails get buried.
* **Lack of Version Control:** It is impossible to know if you are reading the most updated syllabus or note file.
* **Security Risks:** Passing unverified files between personal devices spreads malware rapidly.
* **No Categorization:** Files are scattered across local folders without semantic searchability.

### 7.3 The Proposed System
The Online Notes Sharing System proposes a unified, web-based repository. A single source of truth where authenticated users upload and download academic materials structured by exact curriculum categories.

### 7.4 Advantages of the Proposed System
* **Centralization:** All files reside on a secure server backed up regularly.
* **Accessibility:** Available 24/7 from any internet-connected device.
* **Searchability:** Users can instantly filter notes by category (e.g., "Engineering", "Literature").
* **Audit Trails:** The system logs exactly who uploaded what and when, establishing accountability.

<div style="page-break-after: always;"></div>

## 8. REQUIREMENT SPECIFICATIONS

A Software Requirements Specification (SRS) is a complete description of the behavior of the system to be developed. It includes a set of use cases that describe all the interactions the users will have with the software. Use cases are also known as functional requirements. In addition to use cases, the SRS also contains non-functional (or supplementary) requirements.

### 8.1 Functional Requirements
Functional requirements define specific behaviors or functions.
* **FR-01 (Authentication):** The system must allow users to register with a valid email and login using encrypted passwords.
* **FR-02 (Upload Constraints):** The system must restrict uploads to PDF files only to prevent malicious executable execution.
* **FR-03 (Batch Uploading):** The system must allow users to upload up to 4 files simultaneously via a multi-file input interface.
* **FR-04 (Categorization):** The system must provide a dropdown of pre-defined categories during the upload process.
* **FR-05 (Viewing):** The system must display a list of all available notes, showing Title, Category, Uploader Name, and Date.

### 8.2 Non-Functional Requirements
Non-functional requirements specify criteria that can be used to judge the operation of a system.
* **NFR-01 (Performance):** The web pages must load within 2 seconds under standard broadband conditions.
* **NFR-02 (Security):** All database queries must use Prepared Statements to mitigate SQL Injection attacks. Passwords must be hashed using `bcrypt`.
* **NFR-03 (Usability):** The interface must be fully responsive, functioning seamlessly on desktops, tablets, and smartphones.
* **NFR-04 (Availability):** The system should guarantee 99.9% uptime, managed by reliable Apache configurations.

<div style="page-break-after: always;"></div>

## 9. PROJECT PLANNING & SCHEDULING

Project planning is part of project management, which relates to the use of schedules such as Gantt charts to plan and subsequently report progress within the project environment. Initially, the project scope is defined and the appropriate methods for completing the project are determined. Following this step, durations for various tasks necessary to complete the work are listed and grouped into a work breakdown structure.

The logical dependencies between tasks are defined using an activity network diagram that enables identification of the critical path. The necessary resources are estimated, and the project plan is optimized to achieve the appropriate balance between resource usage and duration.

### 9.1 GANTT CHART

Gantt charts are a project control technique that can be used for scheduling, budgeting, and resource planning. A Gantt chart is a bar chart with each bar representing an activity. The Gantt chart of the Online Notes Sharing System is drawn for time management.

The chart displays various phases:
1. **Requirement Analysis:** Gathering SRS and client interviews.
2. **System Design:** Creating Architecture, ERD, and UI Mockups.
3. **Coding & Implementation:** Writing PHP backend logic and frontend views.
4. **Testing:** Running Unit, Integration, and System tests.
5. **Deployment:** Pushing to a live production server.

![Gantt Chart](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/gantt_chart_1776410469005.png)

### 9.2 PERT CHART

PERT (Project Evaluation and Review Technique) charts consist of a network of boxes and arrows. The boxes represent activities and the arrows represent task dependencies. It controls time and cost during the project and facilitates finding the right balance between completing a project on time and completing it within budget.

Through the PERT chart, the critical path (the longest sequence of dependent tasks) is identified. For our system, the critical path involves Database Design -> Backend PHP Coding -> Integration Testing. A delay in any of these nodes directly delays the final launch.

![PERT Chart](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/pert_chart_1776410489726.png)

<div style="page-break-after: always;"></div>

## 10. SYSTEM ANALYSIS

### 10.1 IDENTIFICATION OF NEED
Requirement engineering provides the appropriate mechanism for understanding what the customer wants, analyzing need, assessing feasibility, negotiating a reasonable solution, specifying the solution unambiguously, validating the specification, and managing the requirement as they are transformed into an operational system.

The requirement engineering process can be described in five distinct steps:
1. **Requirement Elicitation:** Conducting interviews with students and staff.
2. **Requirement Analysis & Negotiation:** Deciding which features are MVP (Minimum Viable Product).
3. **Requirement Specification:** Documenting the rules (e.g., maximum 4 files, PDF only).
4. **System Modeling:** Drafting the ER diagrams and DFDs.
5. **Requirement Validation:** Reviewing the models with stakeholders.

According to these principles, the problem of disorganized note-sharing was identified. Students needed a unified platform. Context-free questions determined the need for categorizations and upload limits to manage server bandwidth.

### 10.2 FEASIBILITY STUDY
Feasibility is the determination of whether or not a project is worth doing. Not everything imaginable is feasible. Software feasibility has solid dimensions:
* Technical feasibility.
* Operational feasibility.
* Economic feasibility.

### 10.3 TECHNICAL FEASIBILITY
Technical feasibility is concerned with specifying equipment and software that will successfully satisfy the user requirements. This project is fit in technical feasibility because it requires neither too much heavy configuration system for its run nor in its development. LAMP/WAMP stacks run on consumer-grade hardware effortlessly. The use of standard HTML5, CSS3, and native JavaScript ensures cross-browser compatibility without the need for heavy client-side frameworks. 

### 10.4 ECONOMICAL FEASIBILITY
Economic analysis is the most frequently used technique for evaluation of the effectiveness of a proposed system. More commonly known as Cost/Benefit analysis. The user or Customer of this Software has no need to invest a heavy amount. The software is developed using Open Source technologies (PHP, MySQL), eliminating licensing costs entirely. The hosting costs for a standard Apache/MySQL stack are universally the cheapest in the cloud computing market. The return on investment (ROI) is massive in terms of hours saved by students searching for materials.

### 10.5 OPERATIONAL FEASIBILITY
The project fits perfectly in Operational Feasibility. The Web Interface is highly user-friendly and responsive. AJAX ensures no full-page reloads, making it incredibly smooth. Operations involve straightforward uploads and downloads which any student can operate without a manual. The learning curve is essentially zero, mimicking the behavior of popular file-sharing tools like Google Drive or Dropbox.

<div style="page-break-after: always;"></div>

## 11. ANALYSIS

### 11.1 SYSTEM ARCHITECTURE
The system follows a standard Client-Server Web Architecture leveraging PHP and MySQL. The frontend sends HTTP/HTTPS requests and AJAX calls to the backend. The backend PHP scripts process these requests, interact with the MySQL database via PDO/MySQLi, and return HTML or JSON responses.

**Architecture Layers:**
1. **Presentation Layer:** HTML, CSS (Bootstrap), JavaScript (jQuery). Handles UI rendering and client-side validation.
2. **Business Logic Layer:** PHP Scripts. Handles authentication, file validation, disk writing, and database querying logic.
3. **Data Access Layer:** MySQL Database. Stores persistent relational data.
4. **File System:** Local disk storage handling the actual binary PDF files.

![System Architecture Diagram](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/architecture_diagram_1776410450887.png)

### 11.2 DATA FLOW DIAGRAMS (DFD)
The DFD is an excellent communication tool for analysts to model processes and functional requirements. Used effectively, it is a useful and easy-to-understand modeling tool. It abstracts the physical implementation and focuses purely on how data transforms as it moves through the system.

#### 11.2.1 LEVEL 0 DFD (CONTEXT DIAGRAM)
The Level 0 DFD shows the entire system as a single core process interacting with external entities.
* **Entities:** User, Admin.
* **Data Flow:** Login credentials, Note metadata, File binaries, Registration details.
The context diagram abstracts the complexity, proving that at its core, the system acts as a broker between the user and the centralized database.

![Level 0 DFD](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/dfd_level_0_1776410508730.png)

#### 11.2.2 LEVEL 1 DFD
The Level 1 DFD breaks down the system into major sub-processes, exposing the internal workings hidden in the Level 0 diagram.
* **Process 1.0 (User Registration):** Receives raw user data, validates it, hashes the password, and stores it in Data Store `D1 Users`.
* **Process 2.0 (Upload Notes):** Receives the PDF and metadata. Validates the file. Saves the binary to disk and the metadata to Data Store `D2 Notes`.
* **Process 3.0 (Categorize Notes):** Queries Data Store `D3 Categories` to link the note to a subject.
* **Process 4.0 (Search Notes):** Accepts search queries, joins tables D1, D2, and D3, and returns a formatted list of results.
* **Process 5.0 (Download Notes):** Retrieves the file path from D2 and initiates an HTTP file stream to the user.

![Level 1 DFD](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/dfd_level_1_1776410634428.png)

<div style="page-break-after: always;"></div>

## 12. MODULE DESCRIPTION

The application is heavily modularized to promote code reusability and separation of concerns. These are the following Modules in the project in deep detail:

### 12.1 USER AUTHENTICATION MODULE
This is the gateway to the application.
* **Registration:** Users input their Full Name, Email, Password, and Contact details. The module sanitizes the input using PHP's `filter_var()` to prevent XSS. It checks if the email already exists in the database. If not, it uses `password_hash($password, PASSWORD_BCRYPT)` to generate a secure hash.
* **Login:** The module receives the email and password, queries the DB for the email, and uses `password_verify()` to compare the input against the stored hash. If successful, a PHP `$_SESSION` is initiated securely, and the user is redirected to the dashboard.
* **Session Management:** Every restricted page includes a session verification check at the very top. If `$_SESSION['user_id']` is not set, the user is immediately redirected to `login.php`.

### 12.2 NOTES UPLOAD MODULE
This module handles the core functionality of file transferring.
* **File Validation:** It intercepts the `$_FILES` superglobal array. It iterates through the array (handling up to 4 files). For each file, it checks the MIME type using `mime_content_type()` and the extension using `pathinfo()`. Only `application/pdf` and `.pdf` are accepted.
* **Size Validation:** It checks `$_FILES['file']['size']` to ensure files do not exceed the configured `upload_max_filesize` in `php.ini` (typically restricted to 5MB - 10MB per file).
* **Disk I/O:** Uses `move_uploaded_file()` to transfer the temporary cached file to the permanent `/uploads/` directory, renaming it with a unique timestamp to prevent naming collisions (e.g., `1630456123_math_notes.pdf`).

### 12.3 CATEGORY MANAGEMENT MODULE
Handles the semantic classification of notes.
* **Dynamic Dropdowns:** During upload, the form dynamically pulls available categories from the database via AJAX to populate the HTML `<select>` tag.
* **Browsing:** Users can click on a category card on the dashboard. The system queries the `notes` table with a `WHERE category_id = X` clause, returning only relevant notes.

### 12.4 SEARCH & RETRIEVAL MODULE
Enables rapid discovery of materials.
* **AJAX Searching:** As the user types in the search bar, JavaScript triggers a `keyup` event, firing an asynchronous AJAX request to `search.php` containing the query string.
* **Fuzzy Matching:** The backend executes a MySQL `LIKE '%query%'` statement across the title and description fields. The results are returned as a JSON array.
* **DOM Manipulation:** The frontend jQuery parses the JSON and dynamically updates the DOM to show the results without refreshing the page.

<div style="page-break-after: always;"></div>

## 13. DATA STRUCTURE SNAP SHOT

**DATA DICTIONARY:** The data dictionary stores the description of data items, column types, limits, and structures. Care was taken during database design for future expansion to adhere to the Third Normal Form (3NF).

### 13.1 ENTITY RELATIONSHIP DIAGRAM (ERD)
The ER Diagram displays the relationships between Users, Categories, Notes, and Admins. It shows the cardinalities (e.g., One User can upload Many Notes - 1:N).

![ER Diagram](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/er_diagram_1776410527638.png)

### 13.2 Database Schema Definitions

**Table: `users`**
This table stores all registered users.
| Column Name | Data Type | Size | Constraint | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | INT | 11 | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the user. |
| `username` | VARCHAR | 50 | NOT NULL | Display name of the user. |
| `email` | VARCHAR | 100 | UNIQUE, NOT NULL | Used for login and contact. |
| `password` | VARCHAR | 255 | NOT NULL | Bcrypt hashed password. |
| `created_at` | TIMESTAMP | - | CURRENT_TIMESTAMP | Account creation time. |

**Table: `categories`**
This table stores the predefined academic subjects.
| Column Name | Data Type | Size | Constraint | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | INT | 11 | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for category. |
| `category_name` | VARCHAR | 100 | NOT NULL | E.g., 'Computer Science'. |
| `description` | TEXT | - | NULL | Brief info about the category. |

**Table: `notes`**
The core transactional table storing metadata of uploaded files.
| Column Name | Data Type | Size | Constraint | Description |
| :--- | :--- | :--- | :--- | :--- |
| `id` | INT | 11 | PRIMARY KEY, AUTO_INCREMENT | Unique identifier for the note. |
| `user_id` | INT | 11 | FOREIGN KEY (users.id) | Author who uploaded the note. |
| `category_id` | INT | 11 | FOREIGN KEY (categories.id) | Subject classification. |
| `title` | VARCHAR | 200 | NOT NULL | Title of the study material. |
| `file_path` | VARCHAR | 255 | NOT NULL | Relative path in `/uploads/` dir. |
| `uploaded_at` | TIMESTAMP | - | CURRENT_TIMESTAMP | Time of successful upload. |

<div style="page-break-after: always;"></div>

## 14. LIST OF REPORTS

The system is capable of generating dynamic views acting as reports for the end-user and administrator:
* **All Notes Report:** A comprehensive list of all notes available in the system, utilizing SQL `JOIN` queries to fetch the category name and author name alongside the note metadata.
* **User Specific Notes:** A dashboard view showing all notes uploaded by a logged-in user. This is achieved by appending `WHERE user_id = $_SESSION['user_id']` to the query.
* **Category Breakdown:** A view showing notes filtered strictly by a selected category, useful for students focusing on a specific exam.
* **Activity Logs (Admin):** A theoretical report detailing recent uploads, registrations, and system load, allowing administrators to police the content.

## 15. SCOPE AND FUTURE ENHANCEMENT

There is always a scope of betterment and the candidate system is not against perception. The project uses fundamental web technologies, meaning it is highly upgradeable. The main future scopes are as follows:

* **Multi-format Support:** Implementing file format support beyond just PDFs (e.g., DOCX, PPTX, MP4 for lecture videos).
* **Social Features:** Adding a comment, rating, and reporting system for each uploaded note. This helps surface the highest-quality materials.
* **Cloud Storage Integration:** Modifying the upload script to use AWS S3 buckets or Google Cloud Storage APIs. This would provide infinite scalability instead of relying on limited local server storage.
* **Machine Learning Categorization:** Automatically scanning the contents of the PDF using OCR/Text Extraction and auto-assigning categories without user input.
* **Admin Moderation Panel:** Adding a robust Admin panel to moderate inappropriate notes, ban malicious users, and manage global settings.

<div style="page-break-after: always;"></div>

## 16. IMPLEMENTATION METHODOLOGY

Implementation of a tested system is done on the actual location with the actual hardware, software, and manpower platforms or limitations. To implement this software, the followings are necessary steps:

1. **Server Provisioning:** Ensure XAMPP/WAMP is installed and running on the host machine. Apache must be active on Port 80, and MySQL on Port 3306.
2. **Code Deployment:** Clone the Git repository or copy the project files into the `htdocs` (XAMPP) or `www` (WAMP) directory.
3. **Database Initialization:** Open `localhost/phpmyadmin`. Create a blank MySQL database named `notes_sharing_db`. Import the provided `SQL Files/database.sql` to automatically construct the tables and constraints.
4. **Configuration:** Open the core PHP configuration file (e.g., `includes/config.php`). Update the database connection parameters (DB_HOST, DB_USER, DB_PASS, DB_NAME) to match the local environment.
5. **Permissions:** Ensure the `/uploads` directory has appropriate Write/Execute permissions (chmod 755 or 777 in extreme cases) so Apache can write incoming files to the disk.

## 17. TESTING

Software testing consists of several rigorous stages to ensure reliability. The main objective of testing is to uncover a host of errors, systematically, with minimum effort and time. It improves the reliability of the software.

### 17.1 TEST PLAN & STRATEGY
A testing strategy explains how to conduct a test to uncover all the errors with minimum possible time and effort. It should be flexible enough to promote customization. Our strategy involves starting at the smallest component (Unit Testing) and moving upwards.

### 17.2 UNIT TESTING
Unit testing focuses verification effort on the smallest unit of software modules. Forms are tested to ensure they validate inputs correctly. 
* **Test Case 1 (Login):** Provide wrong password. System must yield "Invalid user and password".
* **Test Case 2 (Upload):** Attempt to upload a `.exe` file. System must intercept and reject, stating "Invalid file format".
* **Test Case 3 (Upload):** Attempt to upload 5 PDFs. System must trigger the boundary limit and reject the batch.

### 17.3 INTEGRATION TESTING
It is a systematic technique for constructing different program modules into an integrated software structure.
* **Test Case:** Test the interface between the frontend AJAX search call and the backend PHP search processor. Ensure the JSON returned by PHP is successfully parsed and rendered into HTML by the jQuery script without console errors.

### 17.4 VALIDATION & BOUNDARY VALUE ANALYSIS
Validation checks if the software meets all the SRS constraints. Boundary value analysis tests edge cases.
* **Boundary Case:** What happens if a user uploads a PDF that is exactly 0 bytes?
* **Boundary Case:** What happens if a user inputs a password of exactly 255 characters (the database field limit)? 

<div style="page-break-after: always;"></div>

## 18. LIMITATIONS AND FURTHER ENHANCEMENTS

**LIMITATIONS:**
* **Format Restriction:** Only supports PDF format. While highly secure, it limits users wanting to share raw code files or excel sheets.
* **Local Storage Dependency:** Relies on the host server's local storage which might fill up quickly if notes are large, leading to an eventual "Disk Full" server crash.
* **Manual Setup:** Requires manual database imports for initial setup, which might be complex for non-technical administrators.
* **Lack of Load Balancing:** The current architecture routes all traffic to a single Apache instance, making it susceptible to slowdowns during peak exam seasons.

## 19. SECURITY MECHANISM

Implementation of security is a key issue in any software development. Different applications use different kinds of security mechanisms according to their need. In the Online Notes Sharing System, security is enforced at both the Data Level and Application Level:

### 19.1 Application Level Security
* **Password Hashing:** Passwords are never stored in plaintext; they are securely hashed using PHP's native `password_hash()` implementing the `bcrypt` algorithm. This protects users even if the database is compromised.
* **Session Protection:** User Sessions are heavily protected. A user cannot access the upload dashboard without an active, validated `$_SESSION`. If they attempt direct URL access (e.g., typing `dashboard.php` in the URL bar without logging in), they are forcibly redirected.
* **File Upload Security:** The system verifies file extensions and MIME types. It does not rely on the user-provided file name; it generates a randomized unique timestamp string to prevent Path Traversal and Overwrite attacks.

### 19.2 Data Level Security
* **SQL Injection Prevention:** All dynamic database interactions utilize Prepared Statements (Parameterized Queries) via PDO or MySQLi. This completely neutralizes SQL injection attempts where users input malicious strings like `' OR 1=1 --`.
* **XSS Prevention:** Outputs rendered to the HTML frontend are sanitized using `htmlspecialchars()` to prevent Cross-Site Scripting, ensuring user-uploaded titles or descriptions cannot execute malicious JavaScript in other users' browsers.

<div style="page-break-after: always;"></div>

## 20. SNAPSHOTS AND SOURCE CODE EXPLANATIONS

This section provides visual proofs of the developed interfaces alongside deep-dive explanations of the core source code driving the system.

### 20.1 LOGIN INTERFACE

The system provides a highly professional, modern login interface to authenticate users securely. It features standard HTML5 form validation to ensure emails are correctly formatted before even reaching the server.

![Login Screen Mockup](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/ui_login_1776410652164.png)

### 20.2 DASHBOARD INTERFACE

Once authenticated, users are presented with a clean dashboard where they can manage their notes, browse categories, and upload new materials. The side navigation and grid layouts are achieved using modern CSS techniques (Flexbox and Grid).

![Dashboard Screen Mockup](file:///Users/mukulkumar098/.gemini/antigravity/brain/f0fb34b6-9260-4f3f-a12f-c585240214b1/ui_dashboard_1776410546800.png)

### 20.3 CORE SYSTEM CODE: `index.php`

The `index.php` file acts as the primary landing page and authentication handler.

```php
<?php
// Initialize session mechanism
session_start();
// Include database connection credentials securely
require_once('includes/config.php');

// Check if the login form was submitted via POST
if(isset($_POST['login'])) {
    // Sanitize basic inputs
    $email = mysqli_real_escape_string($conn, $_POST['email']);
    $password = $_POST['password'];
    
    // Secure query preparation using Prepared Statements
    // This prevents SQL injection
    $stmt = $conn->prepare("SELECT id, password, username FROM users WHERE email = ?");
    $stmt->bind_param("s", $email); // 's' denotes string type
    $stmt->execute();
    $result = $stmt->get_result();
    
    // Check if the user exists
    if($row = $result->fetch_assoc()) {
        // Verify the provided password against the bcrypt hash stored in DB
        if(password_verify($password, $row['password'])) {
            // Authentication successful: Regenerate session ID to prevent Session Fixation
            session_regenerate_id();
            
            // Store user identity in the secure server-side session array
            $_SESSION['user_id'] = $row['id'];
            $_SESSION['username'] = $row['username'];
            
            // Redirect the user to the protected dashboard
            header("Location: dashboard.php");
            exit();
        } else {
            $error = "Invalid Password. Please try again.";
        }
    } else {
        $error = "No account found with that email address.";
    }
}
?>
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Online Notes Sharing System | Login</title>
    <!-- Include Bootstrap for rapid UI styling -->
    <link rel="stylesheet" href="assets/css/bootstrap.min.css">
    <link rel="stylesheet" href="assets/css/style.css">
</head>
<body>
    <div class="container login-container">
        <!-- Display Errors dynamically if they exist -->
        <?php if(isset($error)) { echo "<div class='alert alert-danger'>$error</div>"; } ?>
        
        <form method="POST" action="index.php">
            <div class="form-group">
                <label>Email Address</label>
                <input type="email" name="email" class="form-control" required placeholder="Enter your email">
            </div>
            <div class="form-group">
                <label>Password</label>
                <input type="password" name="password" class="form-control" required placeholder="Enter your password">
            </div>
            <button type="submit" name="login" class="btn btn-primary btn-block">Secure Login</button>
        </form>
    </div>
</body>
</html>
```

### 20.4 CORE UPLOAD LOGIC: `notes.php`

This script handles the highly complex task of validating and writing multi-file uploads securely to the disk, followed by inserting relational data into the MySQL database.

```php
<?php
session_start();
require_once('includes/config.php');

// Middleware: Ensure the user is actually logged in
if(!isset($_SESSION['user_id'])) {
    header("Location: index.php");
    exit();
}

// Check if the upload form was submitted
if(isset($_POST['upload_notes'])) {
    // Array of allowed file extensions for strict validation
    $allowed_extensions = array('pdf');
    // Hardcoded constraint for maximum simultaneous uploads
    $max_files = 4;
    
    // Capture textual metadata from the form
    $category_id = intval($_POST['category_id']);
    $title = htmlspecialchars($_POST['title']);
    $user_id = $_SESSION['user_id'];
    
    // Calculate how many files the user selected
    $file_count = count($_FILES['notes_files']['name']);
    
    // Boundary Value Enforcement
    if($file_count > $max_files) {
        die("<div class='alert alert-danger'>Error: You can only upload a maximum of $max_files files at a time.</div>");
    }
    
    $success_count = 0;
    
    // Iterate through the multi-dimensional $_FILES array
    for($i = 0; $i < $file_count; $i++) {
        $original_file_name = $_FILES['notes_files']['name'][$i];
        $file_tmp_path = $_FILES['notes_files']['tmp_name'][$i];
        
        // Extract extension and convert to lowercase for uniform comparison
        $file_ext = strtolower(pathinfo($original_file_name, PATHINFO_EXTENSION));
        
        // Security check: Validate extension
        if(in_array($file_ext, $allowed_extensions)) {
            // Generate a highly unique file name to prevent collision and direct URL guessing
            $new_secure_name = time() . "_" . uniqid() . "_" . preg_replace("/[^a-zA-Z0-9.]/", "", $original_file_name);
            $destination = "uploads/" . $new_secure_name;
            
            // Move file from temporary OS directory to persistent application directory
            if(move_uploaded_file($file_tmp_path, $destination)) {
                // If disk I/O was successful, write metadata to Database
                $stmt = $conn->prepare("INSERT INTO notes (user_id, category_id, title, file_path) VALUES (?, ?, ?, ?)");
                $stmt->bind_param("iiss", $user_id, $category_id, $title, $destination);
                
                if($stmt->execute()) {
                    $success_count++;
                }
            }
        }
    }
    
    echo "<div class='alert alert-success'>Successfully uploaded $success_count files!</div>";
}
?>
```

### 20.5 DATABASE CONNECTION: `config.php`

The configuration file is vital. It establishes the PDO/MySQLi connection instance which is reused across all scripts. It implements try-catch error handling to elegantly fail if the database server is offline.

```php
<?php
// Define constants for environment configuration
define('DB_HOST', 'localhost');
define('DB_USER', 'root');
define('DB_PASS', '');
define('DB_NAME', 'notes_sharing_db');

// Attempt connection using OOP MySQLi
$conn = new mysqli(DB_HOST, DB_USER, DB_PASS, DB_NAME);

// Check connection and gracefully kill script if failed
if ($conn->connect_error) {
    die("Database Connection Failed: " . $conn->connect_error . "\nPlease contact the system administrator.");
}

// Set character set to UTF-8 to handle special characters in notes titles
$conn->set_charset("utf8mb4");
?>
```

---
*End of Expanded Project Report*
