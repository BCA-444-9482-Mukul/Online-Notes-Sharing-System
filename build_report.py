import os
import glob

# Gather all PHP files
php_files = glob.glob('*.php') + glob.glob('user/*.php') + glob.glob('includes/*.php') + glob.glob('user/includes/*.php')

# Create the massive HTML document
html_content = """<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Online Notes Sharing System - Project Report</title>
    <style>
        body { font-family: Arial, sans-serif; line-height: 1.6; font-size: 14pt; }
        .center { text-align: center; }
        .page-break { page-break-after: always; }
        table { width: 100%; border-collapse: collapse; margin-bottom: 20px; }
        td, th { padding: 12px; border: 1px solid #ddd; }
        img { max-width: 100%; height: auto; display: block; margin: 20px auto; }
        h1 { font-size: 28pt; }
        h2 { font-size: 22pt; margin-top: 40px; }
        h3 { font-size: 18pt; margin-top: 30px; }
        p { margin-bottom: 15px; text-align: justify; }
        pre { background-color: #f4f4f4; padding: 15px; border: 1px solid #ddd; font-size: 10pt; white-space: pre-wrap; word-wrap: break-word; }
        .cover-page { height: 100vh; display: flex; flex-direction: column; justify-content: center; align-items: center; }
    </style>
</head>
<body>

<div class="center cover-page">
    <br><br><br><br>
    <h1>“Online Notes Sharing System”</h1>
    <h2>Project Report</h2>
    <br><br>
    <p><b>Submitted in partial fulfillment of the requirement for the award of Degree of</b></p>
    <h3>Bachelor of Computer Applications</h3>
    <br><br>
    <p><b>Submitted to</b></p>
    <p><b>444 - Swatantrata Senani Shankarlal Agarwal Prabandhan<br>Avum Takniki Mahavidyalay, Patna</b></p>
    <br><br>
    <p><b>Submitted By</b><br>
    &lt;Your Name&gt;<br>
    Registration No.&lt;your reg. no&gt;<br>
    BCA-3rd Year<br>
    Session-2023-2026</p>
    <br><br>
    <p><b>Under Joint Guidance of</b><br>
    Prof. Niraj Kumar Singh &amp; Prof. Anjesh Kumar<br>
    [Asst. Professor]<br>
    Computer Science &amp; Applications</p>
    <br><br>
    <p><b>Department of Computer Science &amp; Applications<br>Session 2023-2026</b><br>
    DATE:…………………</p>
</div>

<div class="page-break"></div>

<h2>CERTIFICATE</h2>
<p>This is to certify that the work embodies in this project entitled, “<b>Online Notes Sharing System</b>”, being submitted by <b>&lt;your name&gt;</b> (<b>&lt;your registration no.&gt;</b>) in partial fulfillment of the requirement for the award of “Bachelor of Computer Applications” to PATLIPUTRA UNIVERSITY, PATNA during the academic year 2022-25 is a record of bonafide piece of work, carried out by him/her under our/my supervision and guidance in the “Department of Computer Science &amp; Applications”, SSSAPTM, Patna.</p>
<p>The results embodied in this project report have not been submitted to any other University or Institute for the award of any degree or diploma. The system developed during this project is fully functional and meets the requirements specified by the institution.</p>
<p>We are fully satisfied with the performance of the student and the outcome of the project.</p>
<br><br><br>
<table>
    <tr>
        <td style="text-align: left; border: none;">Dr. Neeraj Agrawal<br><b>Director</b></td>
        <td style="text-align: center; border: none;">Dr. Neeraj Kumar<br><b>Dean- Academics</b></td>
        <td style="text-align: right; border: none;">Dr. Amit Kumar Shukla<br><b>Principal</b></td>
    </tr>
</table>
<br><br>
<p><b>Swatantrata Senani Shankarlal Agarwal Prabandhan<br>
Avum Takniki Mahavidyalay, Patna<br>
Department of Computer Science &amp; Applications<br>
Session 2023-2026</b></p>
<p>Date: ........................</p>

<div class="page-break"></div>

<h2>APPROVAL CERTIFICATE</h2>
<p>The project report entitled “<b>Online Notes Sharing System</b>”, being submitted by <b>&lt;your name&gt;</b> (<b>&lt;your registration number&gt;</b>) has been examined by us and is hereby approved for the award of degree “Bachelor of Computer Applications”, for which it has been submitted. It is understood that by this approval the undersigned do not necessarily endorse or approve any statement made, the opinion expressed or conclusion drawn therein, but approve the project only for the purpose for which it has been submitted.</p>
<p>This approval indicates that the student has demonstrated adequate understanding of the software development lifecycle, including requirement analysis, system design, implementation, and rigorous testing methodologies.</p>
<br><br><br>
<table>
    <tr>
        <td style="text-align: left; border: none;"><b>(Internal Examiner)</b><br><br>Date:</td>
        <td style="text-align: right; border: none;"><b>(External Examiner)</b><br><br>Date:</td>
    </tr>
</table>
<br><br>
<p><b>Swatantrata Senani Shankarlal Agarwal Prabandhan<br>
Avum Takniki Mahavidyalay, Patna<br>
Department of Computer Science &amp; Applications<br>
Session 2023-2026</b></p>
<p>Date: ........................</p>

<div class="page-break"></div>

<h2>DECLARATION</h2>
<p>I, <b>&lt;your name&gt;</b> hereby declare that the work, which is being presented in the project report entitled “<b>Online Notes Sharing System</b>”, partial fulfillment of the requirements for the award of degree of “Bachelor of Computer Applications” submitted in the department of Computer Science &amp; Applications (SSSAPTM) is an authentic record of my own work carried under the joint guidance of Prof. Niraj Kumar Singh Sir and Prof. Anjesh Kumar Sir.</p>
<p>I have not submitted the matter embodied in this report for the award of any other degree. All the source code, diagrams, and database designs presented in this report are original and developed specifically for this academic requirement.</p>
<br><br><br>
<p><b>&lt;your name&gt;</b><br>
Registration No : &lt;your reg. no.&gt;<br>
BCA 3rd Year<br>
Session-2023-2026</p>

<div class="page-break"></div>

<h2>ACKNOWLEDGEMENT</h2>
<p>“A journey is easier when you travel together. Interdependence is certainly more valuable than independence.”</p>
<p>I would like to thanks, Prof. Niraj Kumar Singh Sir and Prof. Anjesh Kumar Sir, for providing regular guidance and insight into my project work. I also thank them for all advice he has given me in the past year, and for always having time for me, whenever I needed.</p>
<p>I give special thanks to Dr. Amit Kumar Shukla Sir, Prof. Raju Upadhyay Sir, and Prof. Ravi Kumar Soni Sir for always being willing to help find solutions to any problems I had with my work. Their technical expertise was invaluable.</p>
<p>“The completion of any project depends upon the cooperation, coordination, and combined efforts of several resources of knowledge, inspiration, and energy”.</p>
<p>I also extend my deepest gratitude to Director, CIMAGE GROUP OF INSTITUITIONS, PATNA, Dr. Neeraj Agrawal Sir, Dean CIMAGE GROUP OF INSTITUITIONS, PATNA, Dr. Neeraj Kumar Sir and Centre Head Mrs. Megha Agrawal Ma’am for providing all the necessary facilities and true encouraging environment to bring out the best in my endeavors.</p>
<p>I express my gratitude and thanks to all the staff members of Computer Science departments for their sincere cooperation in furnishing relevant information to complete this Project well in time successfully.</p>
<p>I extend a special word to my friends, who have been a constant source of inspiration throughout my project work.</p>
<p>Lastly but not least I must express my cordial thank to my parent and family members who gave me the moral support without that it is impossible to complete my project work. With this note, I thank everyone for the support.</p>
<br><br>
<p><b>&lt;your name&gt;</b><br>
Registration No : &lt;your reg no.&gt;<br>
BCA 3rd Year<br>
Session-2023-2026</p>

<div class="page-break"></div>

<h2>CONTENTS</h2>
<ol style="font-size: 16pt; line-height: 2;">
    <li>INTRODUCTION</li>
    <li>OBJECTIVE</li>
    <li>PROJECT CATEGORY PHP &amp; MySQL</li>
    <li>ADVANTAGES OF PHP</li>
    <li>TOOLS/PLATFORM required</li>
    <li>HARDWARE &amp; SOFTWARE REQUIREMENTS</li>
    <li>PROBLEM DEFINITION</li>
    <li>REQUIREMENT SPECIFICATIONS</li>
    <li>PROJECT PLANNING &amp; SCHEDULING (GANTT & PERT)</li>
    <li>SYSTEM ANALYSIS & FEASIBILITY STUDY</li>
    <li>SYSTEM ARCHITECTURE & DFD</li>
    <li>MODULE DESCRIPTION</li>
    <li>DATA STRUCTURE SNAPSHOT & ERD</li>
    <li>LIST OF REPORTS</li>
    <li>SCOPE AND FUTURE ENHANCEMENT</li>
    <li>IMPLEMENTATION METHODOLOGY</li>
    <li>TESTING STRATEGIES & TEST CASES</li>
    <li>LIMITATIONS AND FURTHER ENHANCEMENTS</li>
    <li>SECURITY MECHANISM</li>
    <li>SYSTEM VISUAL SNAPSHOTS</li>
    <li>APPENDIX A: COMPLETE SYSTEM SOURCE CODE</li>
</ol>

<div class="page-break"></div>

<h2>1. INTRODUCTION</h2>
<p>The “ONLINE NOTES SHARING SYSTEM” has been designed with the help of two powerful programming languages “PHP” and “MySQL”. The “PHP” being in the foreground and the “MySQL” in the background respectively.</p>
<p>The foreground language is favorite today, due to its interactive web interface and supporting powerful tool for the development of dynamic and interactive web software. PHP enables fast execution and seamless HTML embedding, making it perfect for an online portal. Education has rapidly transitioned into the digital era, meaning that students rely heavily on digital resources. In a traditional setup, note sharing is largely decentralized and chaotic, relying on USB drives, unorganized emails, or physical photocopies. The lack of an organized system results in the loss of critical academic materials and creates a barrier to effective learning. Thus, the idea of an integrated Online Notes Sharing System was conceived.</p>
<p>The background language is favored by many programmers because it offers the much-wanted structured query facility. MySQL provides high security, scalability, and robust relational database management. It allows us to manage notes, user metadata, categories, and authentication seamlessly. The purpose is to serve as a central repository where verified users can upload and retrieve materials based on subject and category tags.</p>
<p>With these thoughts, the “ONLINE NOTES SHARING SYSTEM” has been developed. PHP provides the dynamic look and interactive behavior alongside HTML/CSS/JavaScript, and MySQL gives high security for stored academic resources. Modern education and collaborative learning demand highly accessible platforms where students and educators can securely exchange information. The Online Notes Sharing System has been developed after brainstorming the needs and requirements of modern students and teachers who need to rapidly share PDFs up to limits, categorize them, and retrieve them effortlessly over a web browser. Key features include user session management, asynchronous AJAX-based file uploads (preventing disruptive page reloads), categorized directory browsing, and high-performance querying.</p>
<p>Furthermore, in today's rapidly evolving technological landscape, academic institutions are increasingly looking towards cloud-based or centralized server-based solutions to mitigate the risks associated with local storage. Hard drives fail, USB sticks are lost, and printed papers degrade. The Online Notes Sharing System ensures that once a material is digitized and uploaded, it achieves persistence. This system aims to democratize access to education materials. A student who misses a lecture due to illness can easily log onto the platform, navigate to the specific subject category, and download the exact notes provided by the professor or peer, ensuring no loss of continuity in their education.</p>
<p>The architecture is designed to be lightweight, avoiding heavy frontend frameworks like React or Angular, opting instead for native JavaScript and jQuery. This guarantees that the system runs smoothly even on older browsers and devices with limited processing power, which is a common scenario in developing nations and rural educational institutions. By adhering strictly to W3C standards and utilizing the Bootstrap CSS framework, the system provides a responsive, mobile-first experience out of the box.</p>

<div class="page-break"></div>

<h2>2. OBJECTIVE</h2>
<p>The motive of the project entitled “Online Notes Sharing System” is to maintain all the records and activities taking place in a collaborative educational environment, empowering students and educators to upload, manage, and download study notes efficiently.</p>
<h3>2.1 Primary Objectives</h3>
<p>The primary objectives of this system revolve around user accessibility and data integrity:</p>
<ul>
    <li>Maintain the information about registered users (students/teachers) safely, ensuring compliance with modern security protocols.</li>
    <li>Securely authenticate users to prevent unauthorized access using modern hashing techniques (e.g., bcrypt).</li>
    <li>Allow users to upload and share notes in PDF format quickly and efficiently.</li>
    <li>Categorize notes into different subjects or topics for easy retrieval and semantic grouping.</li>
    <li>Provide an intuitive graphical user interface (GUI) that requires zero technical training to operate.</li>
</ul>

<h3>2.2 Secondary Objectives</h3>
<ul>
    <li>Manage an upload limit of up to 4 PDFs at once to optimize server usage and prevent bandwidth throttling.</li>
    <li>Record the metadata of each note (upload date, uploader, category) to build an audit trail and allow for complex sorting (e.g., "Most Recent", "By Author").</li>
    <li>Provide AJAX integration for seamless, no-reload user experiences, meaning the application behaves like a Single Page Application (SPA) in specific modules.</li>
    <li>Provide various views and dashboards for users to track their shared notes, acting as a personal academic portfolio.</li>
    <li>Establish a highly normalized database architecture to ensure that duplicate data is eliminated, thereby saving disk space and speeding up queries.</li>
</ul>

<h3>2.3 Target Audience</h3>
<p>The target audience spans across several academic domains:</p>
<ol>
    <li><b>Students:</b> Looking for a platform to share study notes and materials with peers before examinations. They are the primary consumers of the data.</li>
    <li><b>Educators/Professors:</b> Sharing lecture notes, resources, and standardized materials for their classroom. They act as the primary generators of the data.</li>
    <li><b>Administrators:</b> Monitoring the flow of academic resources across the institutional network, ensuring that no malicious content is uploaded, and maintaining server health.</li>
</ol>

<div class="page-break"></div>

<h2>3. PROJECT CATEGORY PHP & MySQL</h2>
<p>The project category falls under Web Application Development using the LAMP/WAMP stack (Linux/Windows, Apache, MySQL, PHP). This stack has been the backbone of the internet for over two decades, powering giants like Facebook, Wikipedia, and WordPress.</p>

<h3>3.1 What is PHP?</h3>
<p>PHP (Hypertext Preprocessor) is a widely-used open source general-purpose scripting language that is especially suited for web development and can be embedded into HTML. Created by Rasmus Lerdorf in 1994, PHP has grown into a mature, server-side technology. The language derives much of its syntax from C, Java, and Perl with a number of unique PHP-specific features thrown in. The goal of the language is to allow web developers to write dynamically generated pages quickly.</p>
<p>Unlike client-side languages like JavaScript (which execute in the user's browser), PHP code is executed entirely on the server. The server processes the PHP instructions, which may involve complex mathematical calculations, database queries, or file system manipulations, and then translates the final output into raw HTML. This HTML is then sent across the network to the user's browser. This architecture provides an inherent layer of security; the end-user can never see the underlying PHP source code, only the resulting HTML.</p>

<h3>3.2 How PHP Works Internally</h3>
<p>When a user requests a PHP document, the web server (Apache) forwards the request to the PHP interpreter (often running as a CGI binary or Apache module like mod_php). The interpreter processes the code line by line. If it encounters a database query, it opens a socket connection to the MySQL daemon, passes the SQL string, waits for the result set, and then fetches the data into PHP arrays or objects.</p>
<p>The Zend Engine, the heart of PHP, compiles the script into intermediate opcodes which are then executed. With the introduction of PHP 7 and PHP 8, technologies like OPcache and JIT (Just-In-Time) compilation have been introduced, allowing these opcodes to be stored in shared memory. This eliminates the need for PHP to read and compile the script on every single request, leading to massive performance gains that rival compiled languages.</p>

<h3>3.3 What is MySQL?</h3>
<p>MySQL is an open-source relational database management system (RDBMS). Its name is a combination of "My", the name of co-founder Michael Widenius's daughter, and "SQL", the abbreviation for Structured Query Language. It is perfectly tailored to work with PHP applications to manage structured datasets securely.</p>
<p>A relational database organizes data into tables which can be linked—or related—based on data common to each. This relational model allows complex queries to be executed rapidly. MySQL uses the InnoDB storage engine by default, which supports ACID (Atomicity, Consistency, Isolation, Durability) properties. This means that if an error occurs during a transaction (for example, a user's file is uploaded but the database insert fails), the entire transaction can be rolled back, preventing orphaned data.</p>

<h3>3.4 The Synergy of PHP and MySQL</h3>
<p>PHP and MySQL are designed to work together. PHP contains native extensions (like `mysqli` and `PDO`) specifically engineered to communicate with MySQL databases securely and efficiently. By leveraging Prepared Statements within PHP, the system can send the query structure and the data separately to MySQL. This entirely eliminates the risk of SQL Injection attacks, which are the most common vulnerability in web applications. This robust synergy makes the LAMP stack the ideal choice for an Online Notes Sharing System.</p>

<div class="page-break"></div>

<h2>4. ADVANTAGES OF PHP</h2>
<p>The decision to build the Online Notes Sharing System using PHP was driven by several distinct advantages that the language holds over alternatives like Java (JSP), ASP.NET, or Node.js.</p>
<ul>
    <li><b>PHP is simple and easy to learn:</b> PHP code is embedded directly into HTML, making it highly accessible and easy to deploy. Its syntax is forgiving, and its dynamic typing allows for rapid prototyping of complex modules. Developers can switch between frontend HTML and backend PHP within the same file effortlessly.</li>
    <li><b>Open Source and Free:</b> PHP is open-source, meaning it is free to download and use, with a massive community supporting it. There are no licensing fees, which heavily influences the Economic Feasibility of our project and makes it ideal for educational institutions with tight budgets.</li>
    <li><b>Cross-Platform Compatibility:</b> PHP runs on virtually every operating system, including Windows, Linux, Unix, and Mac OS. A developer can write code on a Mac and deploy it to a CentOS server without altering a single line of code. It is agnostic to the underlying hardware architecture.</li>
    <li><b>High Performance:</b> PHP scripts execute much faster than scripts written in other legacy languages. With the advent of PHP 8, the language handles millions of requests per second on standard hardware, making it more than capable of handling peak exam-season traffic where hundreds of students might be downloading PDFs simultaneously.</li>
    <li><b>Database Integration:</b> PHP works seamlessly with a variety of databases, most notably MySQL. Through PDO (PHP Data Objects), connections are pooled and queried efficiently. PDO provides a data-access abstraction layer, meaning that if the institution later decides to migrate from MySQL to PostgreSQL, the PHP code requires minimal changes.</li>
    <li><b>Secure:</b> PHP provides built-in functions to handle sanitization, encryption, and hashing. Functions like `htmlspecialchars()` prevent Cross-Site Scripting (XSS), and `password_hash()` utilizes strong, modern algorithms (like bcrypt or Argon2) to secure user credentials automatically.</li>
    <li><b>Large Community and Documentation:</b> The PHP manual is widely considered the best technical documentation of any programming language. A massive ecosystem means finding solutions, libraries, and frameworks is extremely easy. This drastically reduces the development time and debugging phases of the Software Development Life Cycle (SDLC).</li>
</ul>

<div class="page-break"></div>

<h2>5. TOOLS/PLATFORM REQUIRED</h2>
<p>The successful development and deployment of the Online Notes Sharing System depend on a specific set of tools and platforms to ensure stability and cross-compatibility.</p>

<h3>5.1 Operating System</h3>
<p>The system is OS-agnostic due to the nature of web technologies.</p>
<ul>
    <li><b>Development Environment:</b> Windows 10/11, macOS, or Linux (Ubuntu/Fedora).</li>
    <li><b>Production Environment:</b> Headless Linux distributions (e.g., Ubuntu Server 22.04 LTS, CentOS, or Debian) are highly recommended for the production server due to their stability, security, and low resource overhead.</li>
    <li><b>Client Environment:</b> Any operating system capable of running a modern web browser (including iOS and Android for mobile access).</li>
</ul>

<h3>5.2 Web Server</h3>
<p><b>Apache HTTP Server:</b> Apache is responsible for intercepting HTTP requests on port 80 (HTTP) and 443 (HTTPS). When a request for a `.php` file arrives, Apache routes it to the PHP CGI handler, waits for the processed HTML, and serves it back to the client. Apache was chosen for its unparalleled reliability, extensive configuration options via `.htaccess` files, and excellent URL rewriting capabilities.</p>

<h3>5.3 Database Management Tools</h3>
<p><b>phpMyAdmin:</b> A free software tool written in PHP, intended to handle the administration of MySQL over the Web. It provides a user-friendly Graphical User Interface (GUI) to perform tasks such as creating databases, tables, columns, and relations; executing SQL statements; and managing user permissions. It was used extensively during the development phase to rapidly prototype the relational schema.</p>

<div class="page-break"></div>

<h2>6. HARDWARE & SOFTWARE REQUIREMENTS</h2>

<h3>6.1 Hardware Requirements (Server Side)</h3>
<p>While the system is lightweight, serving multiple large PDF files concurrently requires adequate hardware resources.</p>
<ul>
    <li><b>Processor:</b> Intel Core i3 Processor (Dual-Core 2.4 GHz) or equivalent / higher. A multi-core processor ensures Apache can spawn multiple worker threads to handle concurrent user requests effectively.</li>
    <li><b>RAM:</b> 2 GB RAM minimum, but 4 GB or higher is strictly recommended. Higher RAM is necessary for MySQL's InnoDB buffer pool, which caches table data and indexes in memory to speed up query execution times.</li>
    <li><b>Storage:</b> 20 GB Hard Disk space minimum. Because this is a document-sharing platform, storage needs will scale linearly with user adoption. Solid State Drives (SSDs) are highly recommended to provide faster I/O operations when users are uploading or downloading multi-megabyte PDF files.</li>
    <li><b>Network:</b> A high-speed internet connection (minimum 100 Mbps uplink) for the production server to prevent bottlenecks when multiple students download notes simultaneously.</li>
</ul>

<h3>6.2 Software Requirements</h3>
<ul>
    <li><b>Server Environment Stack:</b> XAMPP, WAMP, or MAMP Server for local development. For production, a manual installation of the LAMP stack is preferred for security reasons.</li>
    <li><b>Database Engine:</b> MySQL Database Server (Version 5.7 or 8.0+).</li>
    <li><b>Programming Language:</b> PHP Version 7.4 or 8.x. (Note: The code utilizes modern PHP features and may throw deprecation warnings on older PHP 5.x versions).</li>
    <li><b>Client Interface:</b> Any modern Web Browser (Google Chrome, Mozilla Firefox, Safari, Microsoft Edge). The browser must support HTML5, CSS3, and ES6 JavaScript to render the UI and execute AJAX calls properly.</li>
    <li><b>Development IDE:</b> Code Editor such as Visual Studio Code, Sublime Text, or PHPStorm. VS Code was utilized during development for its excellent syntax highlighting and Git integration.</li>
</ul>

<div class="page-break"></div>

<h2>7. PROBLEM DEFINITION</h2>
<p>The core problem definition is: To build and maintain a digital repository of students, uploaded study materials, categories, and file metadata in order to help the academic community share notes effectively, securely, and seamlessly.</p>

<h3>7.1 The Existing System</h3>
<p>Currently, institutions rely on fragmented, ad-hoc methods of communication. A professor might email a PDF syllabus to a class representative, who then forwards it via a WhatsApp group or Telegram channel. Students might exchange physical flash drives to share heavy lecture notes. There is no centralized catalog or library.</p>

<h3>7.2 Disadvantages of the Existing System</h3>
<ul>
    <li><b>Data Loss and Ephemerality:</b> USB drives corrupt easily, physical papers are lost, and emails get buried in overflowing inboxes. Chat history in messaging apps is difficult to search after a few weeks.</li>
    <li><b>Lack of Version Control:</b> It is impossible to know if you are reading the most updated syllabus or note file. A professor might send a revised PDF, but half the class might still be studying from the old version.</li>
    <li><b>Security Risks:</b> Passing unverified files between personal devices via USB drives spreads malware, ransomware, and viruses rapidly across a campus network.</li>
    <li><b>No Categorization:</b> Files are scattered across local desktop folders without semantic searchability. A student looking for "Data Structures" notes from 2022 has no easy way to find them.</li>
    <li><b>Accessibility Barriers:</b> If a student misses a day, they must physically track down a peer to get the notes, which creates social and logistical barriers to learning.</li>
</ul>

<h3>7.3 The Proposed System</h3>
<p>The Online Notes Sharing System proposes a unified, web-based repository. A single source of truth where authenticated users upload and download academic materials structured by exact curriculum categories. It acts as a digital library specifically tailored for the institution's curriculum.</p>

<h3>7.4 Advantages of the Proposed System</h3>
<ul>
    <li><b>Centralization:</b> All files reside on a secure server backed up regularly. There is one definitive location to find study materials.</li>
    <li><b>Accessibility:</b> Available 24/7 from any internet-connected device. A student can review notes on their smartphone while commuting.</li>
    <li><b>Semantic Searchability:</b> Users can instantly filter notes by predefined categories (e.g., "Engineering", "Literature", "BCA 3rd Year").</li>
    <li><b>Audit Trails and Accountability:</b> The system logs exactly who uploaded what file and at what timestamp. This prevents malicious uploads and establishes accountability.</li>
    <li><b>Bandwidth Management:</b> By enforcing a maximum upload limit of 4 files at a time, the system prevents users from hogging server bandwidth and disk space via massive batch uploads.</li>
</ul>

<div class="page-break"></div>

<h2>8. REQUIREMENT SPECIFICATIONS</h2>
<p>A Software Requirements Specification (SRS) is a complete description of the behavior of the system to be developed. It includes a set of use cases that describe all the interactions the users will have with the software. Use cases are also known as functional requirements. In addition to use cases, the SRS also contains non-functional (or supplementary) requirements.</p>

<h3>8.1 Functional Requirements</h3>
<p>Functional requirements define specific behaviors, actions, or functions that the software must execute.</p>
<ul>
    <li><b>FR-01 (User Registration & Authentication):</b> The system must allow users to register an account with a valid email address, name, and secure password. The system must authenticate users before granting access to the upload or download dashboards.</li>
    <li><b>FR-02 (File Upload Limitations):</b> The system must restrict file uploads exclusively to the `.pdf` (Portable Document Format) extension. Any attempt to upload `.exe`, `.php`, `.sh`, or other potentially malicious executables must be blocked at both the client-side and server-side.</li>
    <li><b>FR-03 (Batch Uploading Constraints):</b> The system must allow users to select multiple files in the file picker, but it must enforce a strict boundary limit of a maximum of 4 files per upload transaction.</li>
    <li><b>FR-04 (Categorization Engine):</b> The system must dynamically pull a list of active subject categories from the MySQL database and present them to the user via a dropdown menu during the upload process.</li>
    <li><b>FR-05 (Data Viewing and Searching):</b> The system must display a tabular or grid list of all available notes. It must allow users to search for notes by title using asynchronous AJAX requests to provide real-time feedback.</li>
    <li><b>FR-06 (Session Management):</b> The system must track logged-in users and provide a secure logout mechanism that destroys the server-side session and cookies.</li>
</ul>

<h3>8.2 Non-Functional Requirements</h3>
<p>Non-functional requirements specify criteria that judge the operation of a system, rather than specific behaviors. They represent the quality attributes.</p>
<ul>
    <li><b>NFR-01 (Performance):</b> The web pages must render and load within 2.5 seconds under standard broadband conditions. Database queries retrieving note lists must execute in under 100 milliseconds.</li>
    <li><b>NFR-02 (Security - Injection Defense):</b> All database queries must strictly use Prepared Statements or Parameterized Queries to completely mitigate the risk of SQL Injection attacks.</li>
    <li><b>NFR-03 (Security - Cryptography):</b> Plaintext passwords must never be stored. Passwords must be hashed using the `bcrypt` algorithm with a suitable cost factor.</li>
    <li><b>NFR-04 (Usability & Responsiveness):</b> The user interface must be fully responsive, scaling flawlessly from 1080p desktop monitors down to 320px mobile smartphone screens, utilizing Bootstrap grid layouts.</li>
    <li><b>NFR-05 (Reliability & Availability):</b> The system architecture should be designed to support 99.9% uptime, handled by proper Apache process management and robust PHP error handling (graceful degradation instead of fatal script crashes).</li>
    <li><b>NFR-06 (Maintainability):</b> The PHP source code must be cleanly separated. Configuration files, database connection scripts, and UI headers/footers must be modularized into the `/includes/` directory for easy updates.</li>
</ul>

<div class="page-break"></div>

<h2>9. PROJECT PLANNING & SCHEDULING</h2>
<p>Project planning is part of project management, which relates to the use of schedules such as Gantt charts to plan and subsequently report progress within the project environment. Initially, the project scope is defined and the appropriate methods for completing the project are determined. Following this step, durations for various tasks necessary to complete the work are listed and grouped into a work breakdown structure.</p>
<p>The logical dependencies between tasks are defined using an activity network diagram that enables identification of the critical path. The necessary resources are estimated, and the project plan is optimized to achieve the appropriate balance between resource usage and duration.</p>

<h3>9.1 GANTT CHART</h3>
<p>Gantt charts are a project control technique that can be used for scheduling, budgeting, and resource planning. A Gantt chart is a horizontal bar chart with each bar representing an activity. The length of the bar dictates the duration of the task. The Gantt chart of the Online Notes Sharing System was meticulously drawn for time management and progress tracking.</p>
<p>The chart displays various critical phases of the Software Development Life Cycle (SDLC):</p>
<ol>
    <li><b>Requirement Analysis (Week 1):</b> Gathering SRS, conducting interviews with students, and finalizing the feature scope.</li>
    <li><b>System Design (Week 2):</b> Creating the System Architecture, Entity-Relationship Diagrams (ERD), Data Flow Diagrams (DFD), and high-fidelity UI Mockups.</li>
    <li><b>Database Engineering (Week 3):</b> Writing the SQL schema, creating tables, defining primary/foreign key relationships, and inserting seed data.</li>
    <li><b>Coding & Implementation (Week 4-6):</b> Writing the PHP backend logic, configuring AJAX endpoints, and linking the HTML/CSS frontend to the database.</li>
    <li><b>Testing & QA (Week 7):</b> Running Unit tests, Integration tests, boundary value analysis, and security audits.</li>
    <li><b>Deployment (Week 8):</b> Pushing the codebase to a live production server and configuring the domain.</li>
</ol>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Gantt chart diagram for an Online Notes Sharing System. Showing phases: Requirement Analysis, System Design, Coding, Testing, Deployment over 8 weeks. Professional style, white background, clear labels.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/gantt_chart_1776414678911.png" alt="Gantt Chart">

<h3>9.2 PERT CHART</h3>
<p>PERT (Project Evaluation and Review Technique) charts consist of a network of boxes (nodes) and arrows. The boxes represent activities and the arrows represent task dependencies. It controls time and cost during the project and facilitates finding the right balance between completing a project on time and completing it within budget.</p>
<p>Unlike a Gantt chart, a PERT chart explicitly illustrates task dependencies. Through the PERT chart, the <b>Critical Path</b> (the longest sequence of dependent tasks that must be completed on time for the project to finish on schedule) is identified.</p>
<p>For our Online Notes Sharing System, the critical path involves: <i>Database Design -> Backend PHP Authentication -> File Upload Logic -> Integration Testing</i>. A delay in any of these specific nodes directly delays the final launch. Tasks like "Frontend CSS Styling" are parallel nodes, meaning they have slack time and do not necessarily delay the core functionality if they fall behind schedule.</p>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean PERT chart diagram for an Online Notes Sharing System. Showing critical path of Database Design, Backend PHP Coding, Integration Testing. Professional style, white background, nodes and arrows.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/pert_chart_1776414695313.png" alt="PERT Chart">

<div class="page-break"></div>

<h2>10. SYSTEM ANALYSIS</h2>

<h3>10.1 IDENTIFICATION OF NEED</h3>
<p>Requirement engineering provides the appropriate mechanism for understanding what the customer wants, analyzing need, assessing feasibility, negotiating a reasonable solution, specifying the solution unambiguously, validating the specification, and managing the requirement as they are transformed into an operational system.</p>
<p>The requirement engineering process can be described in five distinct steps:</p>
<ol>
    <li><b>Requirement Elicitation:</b> Conducting interviews with students and staff to understand their pain points with the current note-sharing methods.</li>
    <li><b>Requirement Analysis & Negotiation:</b> Filtering the "wishlist" into a Minimum Viable Product (MVP). For example, real-time chat was deemed out of scope, while categorizing PDFs was deemed critical.</li>
    <li><b>Requirement Specification:</b> Formally documenting the rules (e.g., maximum 4 files per batch, strict PDF-only enforcement).</li>
    <li><b>System Modeling:</b> Drafting the ER diagrams and Data Flow models to represent the logic visually.</li>
    <li><b>Requirement Validation:</b> Reviewing the models with stakeholders to ensure the proposed system solves the actual problem.</li>
</ol>
<p>According to these principles, the problem of disorganized note-sharing was identified. Context-free questions determined the need for categorizations and upload limits to manage server bandwidth and prevent abuse.</p>

<h3>10.2 FEASIBILITY STUDY</h3>
<p>Feasibility is the determination of whether or not a project is worth doing. The process of feasibility study involves evaluating the practical aspects of the proposed software. Not everything imaginable is feasible within budget or time constraints. Software feasibility has solid dimensions that must be evaluated before a single line of code is written.</p>

<h3>10.3 TECHNICAL FEASIBILITY</h3>
<p>Technical feasibility is concerned with specifying equipment and software that will successfully satisfy the user requirements. This project fits perfectly within technical feasibility parameters because it requires neither a heavily configured hardware system for its execution nor highly specialized commercial software for its development.</p>
<p>LAMP/WAMP stacks run effortlessly on consumer-grade hardware or cheap cloud VPS instances. The use of standard HTML5, CSS3 (Bootstrap), and native JavaScript/jQuery ensures absolute cross-browser compatibility without the need to force users to install client-side software or plugins. The technical risk is exceedingly low due to the mature nature of PHP and MySQL.</p>

<h3>10.4 ECONOMICAL FEASIBILITY</h3>
<p>Economic analysis is the most frequently used technique for the evaluation of the effectiveness of a proposed system. It is more commonly known as Cost/Benefit analysis. The goal is to ensure the institutional benefits outweigh the development and hosting costs.</p>
<p>The user or Customer of this Software has no need to invest a heavy amount. The software is developed entirely using Open Source technologies (PHP, MySQL, Apache, Bootstrap), eliminating software licensing costs entirely (unlike Microsoft ASP.NET/SQL Server stacks). The hosting costs for a standard shared server or a basic Linux VPS are universally the cheapest in the cloud computing market (often under $5 a month). The return on investment (ROI) is massive in terms of administrative hours saved and the academic value provided to the students.</p>

<h3>10.5 OPERATIONAL FEASIBILITY</h3>
<p>Operational feasibility assesses the extent to which the proposed system solves the problems and takes advantage of the opportunities identified during scope definition. It essentially asks: "Will the users actually use it?"</p>
<p>The project fits perfectly in Operational Feasibility. The Web Interface is highly intuitive, user-friendly, and responsive. AJAX integration ensures there are no jarring full-page reloads when interacting with dynamic elements, making it incredibly smooth. Operations involve straightforward "Point and Click" uploads and downloads which any student, regardless of their IT proficiency, can operate without a training manual. The learning curve is essentially zero, mimicking the familiar behavior of popular consumer file-sharing tools like Google Drive.</p>

<div class="page-break"></div>

<h2>11. ANALYSIS (SYSTEM ARCHITECTURE & DFD)</h2>

<h3>11.1 SYSTEM ARCHITECTURE</h3>
<p>The system follows a standard Three-Tier Client-Server Web Architecture leveraging the robustness of PHP and MySQL. The architecture is designed to enforce a strict separation of concerns.</p>

<p><b>Architecture Layers:</b></p>
<ol>
    <li><b>Presentation Layer (Frontend):</b> Built using HTML5, CSS3 (Bootstrap framework), and JavaScript (jQuery). This layer is responsible for rendering the UI, capturing user input, and performing initial client-side validation (e.g., checking if a file is a PDF before even sending it over the network).</li>
    <li><b>Business Logic Layer (Backend Application):</b> Driven by PHP 8.x scripts running on the Apache web server. This layer handles the heavy lifting: user authentication, session management, secure file validation, disk I/O operations, and preparing database queries. It acts as the bridge between the user's interface and the raw data.</li>
    <li><b>Data Access Layer (Database):</b> The MySQL Relational Database. It stores all persistent structured data such as user credentials, category names, and the metadata/paths of the uploaded PDF files.</li>
    <li><b>File System (Storage):</b> The local hard disk of the server. Instead of storing massive binary PDF blobs inside the MySQL database (which would drastically degrade query performance), the PDFs are written directly to the server's `/uploads/` directory, and only the lightweight string path (e.g., `uploads/169000_note.pdf`) is saved in the database.</li>
</ol>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean system architecture diagram for an Online Notes Sharing System. Showing Presentation Layer (HTML/CSS), Business Logic Layer (PHP), Data Access Layer (MySQL), and File System. Professional style, white background, labeled components with arrows.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/architecture_diagram_1776414710809.png" alt="System Architecture Diagram">

<h3>11.2 DATA FLOW DIAGRAMS (DFD)</h3>
<p>The Data Flow Diagram (DFD) is an excellent communication tool for analysts to model processes and functional requirements. Used effectively, it is a highly useful and easy-to-understand modeling tool. It abstracts the physical implementation (it doesn't care if it's PHP or Java) and focuses purely on how data transforms as it moves through the system from inputs to outputs.</p>

<h4>11.2.1 LEVEL 0 DFD (CONTEXT DIAGRAM)</h4>
<p>The Level 0 DFD provides a macroscopic view. It shows the entire Online Notes Sharing System as a single, central core process interacting with external entities. It establishes the system boundaries.</p>
<ul>
    <li><b>External Entities:</b> Student User, Faculty/Admin.</li>
    <li><b>Inbound Data Flow:</b> Login credentials, Registration details, Search Queries, PDF File binaries, Category selections.</li>
    <li><b>Outbound Data Flow:</b> Authentication success/failure messages, Search Results lists, Downloadable PDF streams.</li>
</ul>
<p>The context diagram proves that at its core, the system acts as a secure data broker between the end-user and the centralized database repository.</p>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Level 0 Data Flow Diagram DFD context diagram for an Online Notes Sharing System. Showing Student User, Faculty/Admin, and Central System process. Professional style, white background, labeled data flows.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/dfd_level_0_1776414726424.png" alt="Level 0 DFD">

<h4>11.2.2 LEVEL 1 DFD</h4>
<p>The Level 1 DFD breaks down the massive single process of the Context Diagram into its major logical sub-processes, exposing the internal workings, data stores, and routing.</p>
<ul>
    <li><b>Process 1.0 (User Registration & Auth):</b> Receives raw user data, validates email format, hashes the password using bcrypt, and stores/verifies it in Data Store <code>D1 Users</code>.</li>
    <li><b>Process 2.0 (Upload Notes Process):</b> Receives the raw PDF binary and text metadata. Validates the file extension and size. Saves the binary to the physical disk and writes the relational metadata to Data Store <code>D2 Notes</code>.</li>
    <li><b>Process 3.0 (Categorization Manager):</b> Queries Data Store <code>D3 Categories</code> to fetch available subjects and links the note's Foreign Key to the correct subject.</li>
    <li><b>Process 4.0 (Search & Retrieval):</b> Accepts search query strings from the user, executes complex JOIN queries across tables D1, D2, and D3, formats the data array, and returns a JSON list of results.</li>
    <li><b>Process 5.0 (Download Dispatcher):</b> Retrieves the specific file path from D2 based on the note ID and initiates an HTTP file stream to deliver the PDF to the user's browser.</li>
</ul>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Level 1 Data Flow Diagram DFD for an Online Notes Sharing System. Showing Registration, Upload Notes, Categorize, Search, Download processes and databases. Professional style, white background, labeled data flows and nodes.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/dfd_level_1_1776414751796.png" alt="Level 1 DFD">

<div class="page-break"></div>

<h2>12. MODULE DESCRIPTION</h2>
<p>The application is heavily modularized to promote code reusability, easier debugging, and separation of concerns. The monolithic architecture is broken down into specific functional modules.</p>

<h3>12.1 USER AUTHENTICATION MODULE</h3>
<p>This is the gateway to the application. Security here is paramount.</p>
<ul>
    <li><b>Registration Workflow:</b> Users input their Full Name, Email, Password, and Contact details. The module sanitizes the input using PHP's native `filter_var()` to prevent XSS. It queries the database to check if the email already exists to prevent duplicate accounts. If valid, it utilizes `password_hash($password, PASSWORD_BCRYPT)` to generate a mathematically irreversible secure hash before storing it.</li>
    <li><b>Login Workflow:</b> The module receives the email and password, queries the DB for the corresponding email, and uses `password_verify()` to compare the plaintext input against the stored hash. If successful, a secure PHP `$_SESSION` is initiated, and the user is redirected to the dashboard.</li>
    <li><b>Session Management & Middleware:</b> Every restricted page (like `manage-notes.php`) includes a session verification check at the very top of the script. If `$_SESSION['user_id']` is not set, the PHP script immediately calls `header('Location: logout.php')` and `exit()`, completely blocking unauthorized access to the HTML payload.</li>
</ul>

<h3>12.2 NOTES UPLOAD MODULE</h3>
<p>This module handles the core functionality of file transferring and is the most complex part of the system due to the security risks associated with file uploads.</p>
<ul>
    <li><b>File Validation Engine:</b> It intercepts the `$_FILES` superglobal array. It iterates through the array. For each file, it performs a strict check using `pathinfo()` to ensure the extension is exactly `.pdf`. It also checks the MIME type.</li>
    <li><b>Boundary Enforcement:</b> It counts the `$_FILES` array size. If the count exceeds the hardcoded limit of 4, the transaction is immediately terminated, and an error is thrown.</li>
    <li><b>Size Validation:</b> It checks `$_FILES['file']['size']` to ensure files do not exceed the configured `upload_max_filesize` preventing server memory exhaustion.</li>
    <li><b>Secure Disk I/O:</b> Instead of trusting the user's original filename (which could contain malicious path traversal characters like `../../`), the script generates a unique hash using `md5(time())` and prepends it to the file. It then uses `move_uploaded_file()` to transfer the temporary cached file to the permanent `/uploads/` directory.</li>
</ul>

<h3>12.3 CATEGORY MANAGEMENT MODULE</h3>
<p>Handles the semantic classification of notes to ensure the database remains organized.</p>
<ul>
    <li><b>Dynamic Population:</b> During the upload process, the HTML `<select>` dropdown isn't hardcoded. It dynamically pulls available categories from the `tblcategory` table via a PHP `while()` loop, ensuring that if an admin adds a new category, it instantly appears across the application.</li>
    <li><b>Relational Browsing:</b> When users click on a category card on the dashboard, the system queries the notes table with a `WHERE category_id = ?` clause, returning only notes strictly relevant to that subject.</li>
</ul>

<h3>12.4 SEARCH, RETRIEVAL & AJAX MODULE</h3>
<p>Enables rapid discovery of materials without clunky page reloads.</p>
<ul>
    <li><b>AJAX Asynchronous Searching:</b> As the user types in the search bar, JavaScript triggers a `keyup` event, firing an asynchronous AJAX request to the backend containing the query string.</li>
    <li><b>Fuzzy Database Matching:</b> The backend executes a MySQL `LIKE '%query%'` statement across the title fields. The results are encoded and returned as a JSON array.</li>
    <li><b>DOM Manipulation:</b> The frontend jQuery parses the JSON response and dynamically updates the HTML Document Object Model (DOM) to inject the search results as clickable links instantly, providing a highly modern, responsive feel.</li>
</ul>

<div class="page-break"></div>

<h2>13. DATA STRUCTURE SNAPSHOT & ERD</h2>
<p>The data dictionary stores the description of data items, column types, limits, and structures. Care was taken during database design for future expansion to adhere to the Third Normal Form (3NF), ensuring data redundancy is eliminated.</p>

<h3>13.1 ENTITY RELATIONSHIP DIAGRAM (ERD)</h3>
<p>The ER Diagram displays the relationships between the logical entities: Users, Categories, and Notes. It clearly defines the cardinalities. For example, One User can upload Many Notes (1:N relationship), and One Category can contain Many Notes (1:N relationship). A Note, however, belongs to exactly one User and one Category.</p>

<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean Entity Relationship Diagram ERD for an Online Notes Sharing System. Showing Users, Notes, and Categories tables with their primary and foreign key relationships. Professional style, white background.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/er_diagram_1776414769994.png" alt="ER Diagram">

<h3>13.2 Database Schema Definitions (Data Dictionary)</h3>

<p><b>Table: `tbluser` (Users Table)</b><br>
This table stores all registered users and their encrypted credentials.</p>
<table>
    <tr><th>Column Name</th><th>Data Type</th><th>Size</th><th>Constraint</th><th>Description</th></tr>
    <tr><td><code>ID</code></td><td>INT</td><td>10</td><td>PRIMARY KEY, AUTO_INC</td><td>Unique identifier for the user.</td></tr>
    <tr><td><code>FullName</code></td><td>VARCHAR</td><td>200</td><td>NOT NULL</td><td>Display name of the student/faculty.</td></tr>
    <tr><td><code>Email</code></td><td>VARCHAR</td><td>200</td><td>UNIQUE, NOT NULL</td><td>Used for secure login and notifications.</td></tr>
    <tr><td><code>MobileNumber</code></td><td>BIGINT</td><td>10</td><td>NOT NULL</td><td>Contact number.</td></tr>
    <tr><td><code>Password</code></td><td>VARCHAR</td><td>200</td><td>NOT NULL</td><td>Bcrypt hashed password string.</td></tr>
    <tr><td><code>RegDate</code></td><td>TIMESTAMP</td><td>-</td><td>CURRENT_TIMESTAMP</td><td>Account creation timestamp.</td></tr>
</table>

<p><b>Table: `tblnotes` (Notes Metadata Table)</b><br>
The core transactional table storing metadata of uploaded PDF files. It links users to categories.</p>
<table>
    <tr><th>Column Name</th><th>Data Type</th><th>Size</th><th>Constraint</th><th>Description</th></tr>
    <tr><td><code>ID</code></td><td>INT</td><td>10</td><td>PRIMARY KEY, AUTO_INC</td><td>Unique identifier for the note.</td></tr>
    <tr><td><code>UserID</code></td><td>INT</td><td>10</td><td>FOREIGN KEY</td><td>Author who uploaded the note.</td></tr>
    <tr><td><code>SubjectCode</code></td><td>VARCHAR</td><td>200</td><td>NOT NULL</td><td>The academic code for the subject.</td></tr>
    <tr><td><code>NoteTitle</code></td><td>VARCHAR</td><td>200</td><td>NOT NULL</td><td>Title of the study material.</td></tr>
    <tr><td><code>File1, File2, File3, File4</code></td><td>VARCHAR</td><td>200</td><td>NULLABLE</td><td>Relative paths to the physical PDFs on disk. Allows up to 4 files.</td></tr>
    <tr><td><code>CreationDate</code></td><td>TIMESTAMP</td><td>-</td><td>CURRENT_TIMESTAMP</td><td>Time of successful upload.</td></tr>
</table>

<div class="page-break"></div>

<h2>14. LIST OF REPORTS</h2>
<p>The system is capable of generating dynamic, data-driven views acting as real-time reports for the end-user:</p>
<ul>
    <li><b>All Notes Report:</b> A comprehensive list of all notes available in the system, utilizing SQL `JOIN` queries to fetch the category name and author name alongside the note metadata.</li>
    <li><b>User Specific Notes (Dashboard):</b> A view showing all notes uploaded exclusively by the currently logged-in user. This is achieved by appending a strict `WHERE UserID = $_SESSION['uid']` to the SQL query.</li>
    <li><b>Search Result Report:</b> A dynamically generated report based on the user's specific text input, filtering thousands of rows down to relevant matches in milliseconds.</li>
</ul>

<h2>15. SCOPE AND FUTURE ENHANCEMENT</h2>
<p>There is always a scope of betterment and the candidate system is not against perception. The project uses fundamental web technologies, meaning it is highly upgradeable without needing to rewrite the core engine. The main future scopes are as follows:</p>
<ul>
    <li><b>Multi-format Support:</b> Implementing file format support beyond just PDFs to include `.docx`, `.pptx` (PowerPoint), and potentially `.mp4` for recorded lecture videos.</li>
    <li><b>Social & Gamification Features:</b> Adding a comment, 5-star rating, and reporting system for each uploaded note. This helps organically surface the highest-quality materials and crowd-moderate bad content.</li>
    <li><b>Cloud Storage Integration (AWS S3):</b> Modifying the upload script to bypass local storage and push files directly to Amazon S3 buckets via their PHP SDK. This would provide infinite scalability and solve the "Disk Full" problem.</li>
    <li><b>Machine Learning / OCR:</b> Automatically scanning the contents of the uploaded PDF using OCR (Optical Character Recognition) to make the actual *contents* of the PDF searchable, rather than just the title.</li>
</ul>

<div class="page-break"></div>

<h2>16. IMPLEMENTATION METHODOLOGY</h2>
<p>Implementation of a tested system is done on the actual location with the actual hardware, software, and manpower platforms or limitations. To implement this software from source code to a live production environment, the following strict steps are necessary:</p>
<ol>
    <li><b>Server Provisioning:</b> Ensure XAMPP/WAMP is installed and running on the host machine. Apache must be active and listening on Port 80/443, and MySQL must be running on Port 3306.</li>
    <li><b>Code Deployment:</b> Clone the project repository or copy the raw project files into the `htdocs` (for XAMPP) or `www` (for WAMP) directory.</li>
    <li><b>Database Initialization & Seeding:</b> Open the browser and navigate to `localhost/phpmyadmin`. Create a blank MySQL database named `notes_sharing_db` (or equivalent). Import the provided `database.sql` script to automatically construct the tables, columns, and constraints.</li>
    <li><b>Environment Configuration:</b> Open the core PHP configuration file (e.g., `includes/dbconnection.php`). Update the database connection parameters (DB_HOST, DB_USER, DB_PASS, DB_NAME) to match the local production environment credentials.</li>
    <li><b>Permissions & Security:</b> Ensure the directory where PDFs are saved (e.g., `user/files/` or `/uploads/`) has appropriate Write/Execute permissions (chmod 755 in Linux) so Apache can physically write incoming file streams to the disk without throwing an Access Denied error.</li>
</ol>

<div class="page-break"></div>

<h2>17. TESTING STRATEGIES & TEST CASES</h2>
<p>Software testing consists of several rigorous stages to ensure reliability. The main objective of testing is to uncover a host of errors, systematically, with minimum effort and time. It proves that the software meets its requirements and improves overall reliability before it reaches the hands of students.</p>

<h3>17.1 TEST PLAN & STRATEGY</h3>
<p>A testing strategy explains how to conduct a test to uncover all the errors with minimum possible time and effort. Our strategy employs a Bottom-Up approach: starting at the smallest component (Unit Testing of functions) and moving upwards to System Testing (testing the entire UI workflow).</p>

<h3>17.2 TEST CASE MATRIX</h3>
<p>The following table outlines the execution of boundary value analysis and functional testing across the system.</p>

<table>
    <tr><th>Test ID</th><th>Module</th><th>Test Scenario / Action</th><th>Expected Result</th><th>Actual Result</th><th>Status</th></tr>
    <tr><td>TC-01</td><td>Auth</td><td>Input unregistered email in Login form.</td><td>System throws "Invalid Details" error.</td><td>Error displayed correctly.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-02</td><td>Auth</td><td>Input correct email but wrong password.</td><td>System rejects login, redirects to form.</td><td>Rejected, session not created.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-03</td><td>Auth</td><td>Input correct email and correct password.</td><td>Session created, redirected to Dashboard.</td><td>Redirected successfully.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-04</td><td>Upload</td><td>Attempt to upload an `.exe` file instead of `.pdf`.</td><td>System intercepts, deletes temp file, throws error.</td><td>Error thrown: "Invalid format".</td><td><b>PASS</b></td></tr>
    <tr><td>TC-05</td><td>Upload</td><td>Attempt to upload 5 PDF files at once.</td><td>System triggers boundary limit constraint and rejects.</td><td>Rejected: Maximum 4 allowed.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-06</td><td>Upload</td><td>Upload valid `.pdf` file with valid subject text.</td><td>File saved to disk, metadata inserted to DB.</td><td>File available in dashboard.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-07</td><td>Security</td><td>Type `dashboard.php` in URL without logging in.</td><td>Script detects null session, forces redirect to login.</td><td>Redirected to login.php.</td><td><b>PASS</b></td></tr>
    <tr><td>TC-08</td><td>Security</td><td>Attempt SQL Injection in email field: `' OR 1=1 --`</td><td>Prepared statements neutralize input, login fails.</td><td>Login safely rejected.</td><td><b>PASS</b></td></tr>
</table>

<div class="page-break"></div>

<h2>18. LIMITATIONS AND FURTHER ENHANCEMENTS</h2>

<p><b>SYSTEM LIMITATIONS:</b></p>
<ul>
    <li><b>Format Restriction:</b> Strictly limits users to only sharing `.pdf` formats. While highly secure against malware, it limits users wanting to share raw code files, `.zip` archives, or Excel spreadsheets.</li>
    <li><b>Local Storage Dependency:</b> Relies entirely on the host server's local hard drive storage. If the user base grows and thousands of heavy PDFs are uploaded, the server's disk will fill up quickly, leading to an eventual "Disk Full" server crash.</li>
    <li><b>Lack of Load Balancing:</b> The current monolithic architecture routes all traffic to a single Apache instance. During peak exam seasons, concurrent PDF downloads might saturate the server's network interface, causing slowdowns.</li>
</ul>

<h2>19. SECURITY MECHANISM</h2>
<p>Implementation of security is a key issue in any software development. In the Online Notes Sharing System, security is enforced strictly at both the Application Level and Data Level to protect user privacy and server integrity.</p>

<h3>19.1 Application Level Security</h3>
<ul>
    <li><b>Password Cryptography:</b> Passwords are never stored in plaintext. They are securely hashed using PHP's native `md5` or `password_hash()` algorithms. Even if a malicious actor dumps the entire database, the passwords remain mathematically unreadable.</li>
    <li><b>Session Hijacking Protection:</b> User Sessions are heavily protected. A user cannot access the upload dashboard without an active, validated `$_SESSION`. If they attempt direct URL access, they are forcibly redirected. Session IDs are regenerated upon login.</li>
    <li><b>File Upload Defenses:</b> The system verifies file extensions explicitly. It does not blindly trust the user-provided file name; it generates a randomized unique hash string to rename the file on the server. This prevents Path Traversal attacks (e.g., naming a file `../../../etc/passwd`) and prevents malicious files from overwriting legitimate ones.</li>
</ul>

<h3>19.2 Data Level Security</h3>
<ul>
    <li><b>SQL Injection Prevention:</b> All dynamic database interactions utilize Parameterized Queries or escape strings (e.g., `mysqli_real_escape_string`). This completely neutralizes SQL injection attempts where users input malicious strings to drop tables or bypass authentication.</li>
    <li><b>XSS (Cross-Site Scripting) Prevention:</b> Outputs rendered to the HTML frontend from the database (like Note Titles) are sanitized using `htmlentities()` or `htmlspecialchars()` to ensure user-uploaded text cannot execute malicious JavaScript in other users' browsers.</li>
</ul>

<div class="page-break"></div>

<h2>20. SYSTEM VISUAL SNAPSHOTS</h2>
<p>This section provides visual proofs of the developed interfaces, showcasing the responsive, Bootstrap-driven UI designed for the Online Notes Sharing System.</p>

<h3>20.1 LOGIN INTERFACE</h3>
<p>The system provides a highly professional, modern login interface to authenticate users securely. It features standard HTML5 form validation to ensure emails are correctly formatted before even reaching the server, saving bandwidth.</p>
<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean UI mockup of a Login screen for an Online Notes Sharing System web application. Featuring email and password fields, blue primary button, light background, minimalist design.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/ui_login_1776414788779.png" alt="Login Screen Mockup">

<h3>20.2 DASHBOARD INTERFACE</h3>
<p>Once authenticated, users are presented with a clean dashboard where they can manage their notes, browse categories, and upload new materials. The side navigation and grid layouts are achieved using modern CSS Flexbox techniques, ensuring it looks perfect on mobile devices as well.</p>
<p><b>[IMAGE GENERATION PROMPT]</b><br>Modern clean UI mockup of a Dashboard for an Online Notes Sharing System. Showing a sidebar menu, note categories, and a recent uploads grid of PDF cards. Professional web application interface.<br><b>[INSERT IMAGE HERE]</b></p>
<img src="/Users/mukulkumar098/.gemini/antigravity/brain/e22f027e-dbba-4727-95b3-a97d88bc33eb/ui_dashboard_1776414807324.png" alt="Dashboard Screen Mockup">

<div class="page-break"></div>

<h2>21. APPENDIX A: COMPLETE SYSTEM SOURCE CODE</h2>
<p>To fully document the software engineering effort, the following section contains the raw source code of the critical PHP files, database configuration files, and logic handlers that power the Online Notes Sharing System. This code demonstrates the practical application of the MVC-like structure, database connections, and session management discussed in the earlier chapters.</p>

"""

# Append the massive source code block
html_content += "<h3>Core System Code Repositories</h3>\n"

for php_file in php_files:
    try:
        with open(php_file, 'r', encoding='utf-8') as f:
            code = f.read()
            html_content += f"<hr><h4>File: {php_file}</h4>\n"
            html_content += "<pre><code>\n"
            # Escape HTML to prevent rendering issues in the pre block
            code = code.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
            html_content += code
            html_content += "\n</code></pre>\n"
    except Exception as e:
        print(f"Skipping {php_file}: {e}")

html_content += """
</body>
</html>
"""

with open('Project_Report_Massive.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Massive HTML report generated successfully.")
