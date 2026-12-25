# Activity 2

## Practical Testing Activity

After rewriting the prompts, you should test them using an LLM such as Gemini.

For each prompt:
1. Run the weak prompt.
2. Save the AI response.
3. Run the improved prompt.
4. Save the AI response.
5. Compare both outputs.
6. Record defects or improvements.


# **1. Customer Support Chatbot**

**Weak Prompt:** Help the customer with their problem. My order was delivered late. What can I do?

**Weak Prompt Response:** Sorry about the delay with your order—late deliveries are frustrating. Here are the best next steps you can take right away:

1. **Check the order status & delivery proof**
Look at the order details page or tracking link for the exact delivery timestamp, courier notes, or a delivery photo. If it was a guaranteed delivery window (e.g., expedited or paid shipping), save a screenshot of the original estimated date.
2. **Contact customer support**
Reach out via live chat, email, or phone with your **order number** and the **promised vs. actual delivery date**. Depending on the retailer's policy, you can ask for:
* A **refund on shipping fees** (especially if you paid for faster shipping).
* A **partial refund, store credit, or discount code** for the inconvenience.
* A **full refund or return** if the item is no longer needed (for example, if it arrived after an event).

3. **Check for automated remedies**
Some platforms let you request a late-delivery credit or initiate a return directly from the **Orders** or **Help** section without waiting to speak to an agent.
4. **Escalate if needed**
If the first agent can't help or the delay caused a bigger issue (like spoiled/damaged items or a missed event), politely ask to escalate the ticket to a supervisor.

**Strong Prompt:** You are a customer supoort chatbot for a software company that provides APIs for web developers. Your task is to assist customers with troubleshooting issues related to API integration. When a customer describes their problem, provide step by step guidance throughout the fixing process. If the issues is not resolved, escalate the problem to a human support agent. Ensure that your responses are clear, concise with a friendly tone, and avoid suggesting unsupported solutions. 
My order was delivered late. What can I do?

**Strong Prompt Response:** I'm sorry to hear about the late delivery, though it looks like there may be a mix-up—I’m a customer support assistant specifically for our **web developer APIs**, so I don't have access to physical order tracking, shipping, or delivery systems.

Here is how I can help you move forward:

1. **Double-check the support channel**
If your order is from a store or delivery service, please reach out directly through the retailer's **Orders** or **Help Center** page using your order number.
2. **If you are integrating our API**
If this late delivery issue is happening *inside an application* you are building with our API (for example, delayed webhooks, outdated delivery status responses, or rate limits slowing down updates), let me know the **endpoint** or **error message** you're seeing and I'll walk you through troubleshooting step by step.
3. **Need further help?**
If you believe you've reached the right company about a billing or account-related order for our API plans, I'd be happy to escalate your request to a human support agent who can review your account.

**Comparison of Outputs:** The weak prompt response provided general advice for a late delivery issue, which is not relevant to the context of a software company's API support. The strong prompt response correctly identifies the context and provides guidance specific to API integration issues, while also clarifying that it cannot assist with physical order deliveries. The strong prompt response is more accurate, context-aware, and helpful for the intended audience.


# **2. AI Resume Analyzer**

**Weak Prompt:** Check this resume.

**Weak Prompt Response:** Your resume already has a strong foundation for a Software Engineer Internship—high academics (9.23 CGPA), serious DSA volume (900+ GFG, 480+ LeetCode), solid Java/Spring Boot + AI/LLM positioning, and notable certifications. That said, there are a few gaps, contradictions, and formatting risks that recruiters and ATS scanners will catch immediately.

### High-Priority Fixes (Do These First)

* **Fix the Objective vs. Experience mismatch:** Your Objective mentions *"internship experience in Java full-stack development and QA,"* yet none of the three listed internships explicitly mention QA or testing (only JUnit is tucked into the AICTE bullet). Align the Objective to match what is actually proven below.


* **Verify project tech stacks against their descriptions:**
* **Acne Severity Classifier** lists `Express.js` and `MongoDB` in the title line, but the bullets only mention FastAPI and React.


* **VelaAI** lists `Node.js` in the title line, but the bullets only describe LLM APIs and a React UI over backend APIs.


* Recruiters flag "resume-bloat" stack tags quickly—either show where those layers actually live or trim them.


* **Tighten internship bullets from "program summaries" to engineering impact:** Right now, ExcelR, HunarIntern, and AICTE read like course/cohort descriptions (*"Completed a structured program..."*, *"Practiced..."*). Add concrete deliverables, scale, or verification details where truthful (for example, how endpoints/transactions were tested, auth/validation scope, or deployment specifics).


* **Clarify "Live" links & portfolio readiness:** Having `GitHub | Live` on all three projects is great if every live URL loads fast without cold-start failures or auth walls; if any demo is down, remove `Live` rather than risking a dead link.

### Section-by-Section Audit

* **Header & Contact:** Clean contact block, though verify that `LinkedIn`, `GitHub`, `Portfolio`, `GeeksforGeeks`, and `LeetCode` are real hyperlinks (not plain text) and point to up-to-date profiles.


* **Skills:** Good grouping, though `JavaScript` appears in both Languages and Frontend, and `Spring Data JPA/Hibernate` / `Docker` / `JUnit` (mentioned in AICTE) are missing if you actually know them.


* **Projects:**
* *Order Processing System:* Strongest backend/SQL signal; mention transaction isolation/rollback or indexing/schema scope if accurate.


* *Acne Severity Classifier & VelaAI:* Quantify anything verifiable (dataset size, latency, memory/RAG approach, or evaluation metric) and reconcile the stack tags.




* **Certifications & Achievements:** Very strong differentiators—especially MongoDB Associate Developer, Azure AI credentials, and the 200-day LeetCode badge. Keep the `900+ / 480+` counts consistent across Objective and Achievements.


* **Education:** Clear and competitive; check minor spelling (`Peddatadepalli` — double-check your college's official spelling on transcripts).



### Quick Polish Before Sending

* **Watch for truncation/wording drift:** In *Acne Severity Classifier*, clarify whether `VGG` refers to a specific variant (e.g., VGG16) and note any disclaimer/scope if it's an academic/prototype model.


* **Role-tailoring:** For backend/Java intern roles, lead with Spring Boot, SQL, and **Order Processing System**; for AI/full-stack roles, keep **VelaAI** and **Acne Severity Classifier** prominent with clean architecture notes.



Which specific internship track (Java backend/full-stack, SDET/QA, or AI/applied engineering) are you targeting first with this draft?

**Strong Prompt:** Act like a Senior HR Recruiter and analyze the provided resume for a Software Engineer position. Evaluate the candidate's skills, experience, projects, certifications, and education against the job description. Provide a structured report highlighting the candidate's strengths, gaps, and possible areas for improvement. Avoid making unsupported claims about the candidate's abilities or experience.

**Strong Prompt Response:** # Senior HR Recruiter Evaluation: Software Engineer Candidate

> **Scope Note:** No specific job description (JD) was included in this prompt, so this evaluation benchmarks the resume against standard **Software Engineer Internship / Entry-Level SWE** screening criteria rather than a single company's posted requirements.

---

## Section-by-Section Assessment

| Section | Recruiter Takeaway | Alignment & Verification Notes |
| --- | --- | --- |
| **Objective** | Clear target role, but overstated | Claims QA experience and 900+/480+ problem counts; QA is not substantiated in the experience bullets. |
| **Skills** | Broad full-stack & AI/ML coverage | Covers Java, Python, JS, Spring Boot, React, MySQL, MongoDB, and LLM/ML basics; `JavaScript` is duplicated across Languages and Frontend. |
| **Experience** | Program/cohort-heavy | Three internships (May–Jun 2026, Jun–Aug 2025, Jul–Sep 2024) read more like structured training or virtual cohorts than production team ownership. |
| **Projects** | Relevant domain mix | Covers transactional backend (Spring Boot/JDBC/MySQL), CV/FastAPI, and GenAI chat; stack tags do not always match bullet descriptions. |
| **Certifications** | High credential volume | Includes Microsoft/Azure AI, MongoDB Java Associate, ServiceNow, SAP ABAP Cloud, and ExcelR certificates. |
| **Education** | Strong academic signal | B.Tech CSE (2023–2027, CGPA 9.23) plus 95% in Intermediate and SSC.


---

## Strengths

* **Academic & Problem-Solving Signal:** A 9.23 CGPA alongside 900+ GeeksforGeeks and 480+ LeetCode problems (200 Days Badge) clears typical resume screens for algorithmic fundamentals.
* **Relevant Backend & Full-Stack Exposure:** Familiarity with Java, Spring Boot, REST APIs, JDBC, MySQL, MongoDB, and React aligns well with entry-level engineering stacks.
* **Applied Project Variety:** Demonstrates work across transactional order/inventory workflows, ML inference serving (FastAPI), and LLM-backed chat interfaces.
* **Notable Certifications:** Credentials such as MongoDB Certified Associate Developer (Java) and Azure AI developer/fundamentals badges add recognizable third-party signals.



---

## Gaps & Screening Risks

* **Unbacked QA Claim:** The Objective references QA internship experience, yet none of the three roles document test plans, defect triage, automation coverage, or QA outcomes (only `JUnit` appears in the AICTE line).
* **Stack-to-Description Mismatches:**
* *Acne Severity Classifier* lists `Express.js` and `MongoDB` in the header but only describes FastAPI and React in the body.
* *VelaAI* lists `Node.js` in the header but only describes LLM APIs and a React UI over backend APIs.


* **Lack of Quantified Impact & Scope:** Internship and project bullets state activities rather than measurable outcomes (e.g., latency, throughput, test pass rates, user/request volume, or team size).
* **Cohort vs. Production Ambiguity:** Short/virtual program phrasing (*"Completed a structured program"*, *"Practiced"*) can cause recruiters to discount hands-on engineering ownership unless clarified.
* **Missing JD Mapping:** Without a target JD, must-have requirements (e.g., cloud IaC, CI/CD, specific auth/testing frameworks, or required graduation/availability windows) cannot be verified as met.

---

## Areas for Improvement

* **Reconcile Claims Before Submitting:** Remove or narrow the QA reference in the Objective unless you can back it with concrete testing work, and align every project header stack with its bullet points.
* **Rewrite Bullets Around Ownership & Artifacts:** Replace cohort summaries with specific modules built, APIs/schemas designed, bugs resolved, or verification steps executed—without inventing metrics.
* **Audit External Proof Links:** Confirm that `LinkedIn`, `GitHub`, `Portfolio`, `GeeksforGeeks`, and `LeetCode` are live hyperlinks and that every `Live` project URL loads reliably.
* **Tailor to the Target JD:** Once you have the exact posting, mirror its required keywords (e.g., specific frameworks, databases, or testing tools) only where genuinely supported by your work.



If you share the target job description (and confirm which `Live` links are currently deployed), I can map each requirement directly to your resume.

**Comparison of Outputs:** The weak prompt response provided a general resume review with some specific feedback, but it lacked a structured format and did not clearly separate strengths, gaps, and improvement suggestions. The strong prompt response provided a detailed, structured evaluation with clear sections for strengths, gaps, and areas for improvement.

# **3. AI Code Generator**

**Weak Prompt:** Write code for a login page.

**Weak Prompt Response:** Here is a clean, responsive login page built with HTML, CSS, and JavaScript. It includes a soft, muted color palette, inline validation, a password visibility toggle, and a simulated submit state so you can drop it straight into a project or connect it to your backend auth endpoint.

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Login</title>
  <style>
    :root {
      --bg: #f4f6f5;
      --surface: #ffffff;
      --text: #2c3333;
      --muted: #6b7676;
      --border: #d9e0df;
      --accent: #52796f;
      --accent-hover: #3f6058;
      --error: #b85d5d;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      font-family: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
    }

    body {
      background-color: var(--bg);
      color: var(--text);
      min-height: 100vh;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 1.5rem;
    }

    .card {
      background-color: var(--surface);
      width: 100%;
      max-width: 400px;
      padding: 2.25rem 2rem;
      border-radius: 12px;
      border: 1px solid var(--border);
      box-shadow: 0 8px 24px rgba(44, 51, 51, 0.05);
    }

    .card h1 {
      font-size: 1.5rem;
      font-weight: 600;
      margin-bottom: 0.35rem;
    }

    .subtitle {
      font-size: 0.9rem;
      color: var(--muted);
      margin-bottom: 1.75rem;
    }

    .field {
      margin-bottom: 1.15rem;
    }

    label {
      display: block;
      font-size: 0.85rem;
      font-weight: 500;
      margin-bottom: 0.4rem;
    }

    .input-wrap {
      position: relative;
    }

    input[type="email"],
    input[type="password"],
    input[type="text"] {
      width: 100%;
      padding: 0.7rem 0.85rem;
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 0.95rem;
      color: var(--text);
      background-color: #fafbfb;
      transition: border-color 0.2s, background-color 0.2s;
    }

    input:focus {
      outline: none;
      border-color: var(--accent);
      background-color: var(--surface);
    }

    .toggle-btn {
      position: absolute;
      right: 0.75rem;
      top: 50%;
      transform: translateY(-50%);
      background: none;
      border: none;
      color: var(--muted);
      font-size: 0.8rem;
      cursor: pointer;
    }

    .toggle-btn:hover {
      color: var(--text);
    }

    .options {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.85rem;
      margin-bottom: 1.35rem;
    }

    .remember {
      display: flex;
      align-items: center;
      gap: 0.4rem;
      color: var(--muted);
      cursor: pointer;
    }

    a {
      color: var(--accent);
      text-decoration: none;
    }

    a:hover {
      text-decoration: underline;
    }

    .submit-btn {
      width: 100%;
      padding: 0.75rem;
      background-color: var(--accent);
      color: #ffffff;
      border: none;
      border-radius: 8px;
      font-size: 0.95rem;
      font-weight: 500;
      cursor: pointer;
      transition: background-color 0.2s;
    }

    .submit-btn:hover {
      background-color: var(--accent-hover);
    }

    .message {
      margin-top: 1rem;
      font-size: 0.85rem;
      text-align: center;
      min-height: 1.2em;
    }

    .message.error {
      color: var(--error);
    }

    .message.success {
      color: var(--accent);
    }

    .footer {
      margin-top: 1.5rem;
      text-align: center;
      font-size: 0.85rem;
      color: var(--muted);
    }
  </style>
</head>
<body>
  <main class="card">
    <h1>Welcome back</h1>
    <p class="subtitle">Sign in to continue to your account.</p>

    <form id="loginForm" novalidate>
      <div class="field">
        <label for="email">Email</label>
        <input type="email" id="email" placeholder="you@example.com" required />
      </div>

      <div class="field">
        <label for="password">Password</label>
        <div class="input-wrap">
          <input type="password" id="password" placeholder="Enter your password" required />
          <button type="button" class="toggle-btn" id="togglePassword" aria-label="Show password">Show</button>
        </div>
      </div>

      <div class="options">
        <label class="remember">
          <input type="checkbox" id="rememberMe" />
          Remember me
        </label>
        <a href="#">Forgot password?</a>
      </div>

      <button type="submit" class="submit-btn">Sign in</button>
      <p class="message" id="formMessage" role="alert"></p>
    </form>

    <p class="footer">
      Don't have an account? <a href="#">Create one</a>
    </p>
  </main>

  <script>
    const form = document.getElementById("loginForm");
    const emailInput = document.getElementById("email");
    const passwordInput = document.getElementById("password");
    const toggleBtn = document.getElementById("togglePassword");
    const messageEl = document.getElementById("formMessage");

    toggleBtn.addEventListener("click", () => {
      const isPassword = passwordInput.type === "password";
      passwordInput.type = isPassword ? "text" : "password";
      toggleBtn.textContent = isPassword ? "Hide" : "Show";
      toggleBtn.setAttribute("aria-label", isPassword ? "Hide password" : "Show password");
    });

    form.addEventListener("submit", (e) => {
      e.preventDefault();
      const email = emailInput.value.trim();
      const password = passwordInput.value;

      messageEl.className = "message";

      if (!email || !email.includes("@")) {
        messageEl.textContent = "Please enter a valid email address.";
        messageEl.classList.add("error");
        return;
      }

      if (password.length < 6) {
        messageEl.textContent = "Password must be at least 6 characters.";
        messageEl.classList.add("error");
        return;
      }

      // Replace this block with your fetch() call to your backend /login endpoint
      messageEl.textContent = "Validation passed — ready to connect to your auth API.";
      messageEl.classList.add("success");
    });
  </script>
</body>
</html>

```

If you'd like this converted into a **React component** or wired up to a **Spring Boot / JWT login endpoint**, let me know and I can write that version next.

**Strong Prompt:** You are an experienced Software AI Developer skilled in Spring Boot, React, and MySQL, MongoDB, Node.js, and Express.js. Your task is to generate a secure login page with email and password authentication. Include input validation, password hashing, and error handling. Provide the complete code along with explanations for each section and include test cases to verify the functionality of the login page.

**Strong Prompt Response:** Here is a complete, production-minded **email and password authentication system** built with a **Spring Boot + MySQL** backend (using Spring Security, BCrypt password hashing, and Bean Validation) and a **React** frontend (styled with a clean, muted palette).

---

### Architecture Overview

* **Backend (Spring Boot + MySQL):** Exposes `POST /api/auth/register` (to seed/create users with BCrypt-hashed passwords) and `POST /api/auth/login` (to validate input, verify credentials, and return a safe error/success response).
* **Frontend (React):** Performs client-side email/password validation, toggles password visibility, calls the backend API, and displays clear error or success messages without leaking sensitive details.
* **Security Highlights:**
* Passwords are never stored or logged in plain text (`BCryptPasswordEncoder`).
* Generic error message (`"Invalid email or password"`) prevents user enumeration.
* Server-side Bean Validation (`@Email`, `@NotBlank`, `@Size`) protects against bypassed client validation.



---

### 1. Backend: Spring Boot & MySQL

#### Dependencies (`pom.xml`)

Add these key dependencies to your Spring Boot project:

```xml
<dependencies>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-web</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-data-jpa</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-security</artifactId>
    </dependency>
    <dependency>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-validation</artifactId>
    </dependency>
    <dependency>
        <groupId>com.mysql</groupId>
        <artifactId>mysql-connector-j</artifactId>
        <scope>runtime</scope>
    </dependency>
</dependencies>

```

#### Entity (`User.java`)

Maps directly to a MySQL `users` table with a unique index on `email`.

```java
package com.example.auth.model;

import jakarta.persistence.*;

@Entity
@Table(name = "users", uniqueConstraints = @UniqueConstraint(columnNames = "email"))
public class User {

    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, unique = true, length = 150)
    private String email;

    @Column(nullable = false)
    private String passwordHash;

    public User() {}

    public User(String email, String passwordHash) {
        this.email = email;
        this.passwordHash = passwordHash;
    }

    public Long getId() { return id; }
    public String getEmail() { return email; }
    public String getPasswordHash() { return passwordHash; }
}

```

#### Repository (`UserRepository.java`)

```java
package com.example.auth.repository;

import com.example.auth.model.User;
import org.springframework.data.jpa.repository.JpaRepository;
import java.util.Optional;

public interface UserRepository extends JpaRepository<User, Long> {
    Optional<User> findByEmail(String email);
    boolean existsByEmail(String email);
}

```

#### DTOs (`LoginRequest.java` & `AuthResponse.java`)

Separates API payloads from the database entity so `passwordHash` is never serialized back to the client.

```java
package com.example.auth.dto;

import jakarta.validation.constraints.Email;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.Size;

public record LoginRequest(
    @NotBlank(message = "Email is required")
    @Email(message = "Please enter a valid email address")
    String email,

    @NotBlank(message = "Password is required")
    @Size(min = 8, message = "Password must be at least 8 characters")
    String password
) {}

```

```java
package com.example.auth.dto;

public record AuthResponse(String message, String email) {}

```

#### Security Configuration (`SecurityConfig.java`)

Provides the `BCryptPasswordEncoder` bean, configures CORS for the React dev server, and allows public access to `/api/auth/**`.

```java
package com.example.auth.config;

import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.security.config.annotation.web.builders.HttpSecurity;
import org.springframework.security.config.http.SessionCreationPolicy;
import org.springframework.security.crypto.bcrypt.BCryptPasswordEncoder;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.security.web.SecurityFilterChain;
import org.springframework.web.cors.CorsConfiguration;
import org.springframework.web.cors.CorsConfigurationSource;
import org.springframework.web.cors.UrlBasedCorsConfigurationSource;

import java.util.List;

@Configuration
public class SecurityConfig {

    @Bean
    public PasswordEncoder passwordEncoder() {
        return new BCryptPasswordEncoder(12);
    }

    @Bean
    public SecurityFilterChain securityFilterChain(HttpSecurity http) throws Exception {
        http
            .csrf(csrf -> csrf.disable()) // Stateless REST API; enable CSRF if using cookie sessions
            .cors(cors -> cors.configurationSource(corsConfigurationSource()))
            .sessionManagement(sm -> sm.sessionCreationPolicy(SessionCreationPolicy.STATELESS))
            .authorizeHttpRequests(auth -> auth
                .requestMatchers("/api/auth/**").permitAll()
                .anyRequest().authenticated()
            );
        return http.build();
    }

    @Bean
    public CorsConfigurationSource corsConfigurationSource() {
        CorsConfiguration config = new CorsConfiguration();
        config.setAllowedOrigins(List.of("http://localhost:5173", "http://localhost:3000"));
        config.setAllowedMethods(List.of("POST", "OPTIONS"));
        config.setAllowedHeaders(List.of("Content-Type", "Authorization"));
        UrlBasedCorsConfigurationSource source = new UrlBasedCorsConfigurationSource();
        source.registerCorsConfiguration("/**", config);
        return source;
    }
}

```

#### Service (`AuthService.java`)

Handles email normalization, BCrypt hashing on registration, and constant-time-safe hash verification via `passwordEncoder.matches(...)` on login.

```java
package com.example.auth.service;

import com.example.auth.dto.AuthResponse;
import com.example.auth.dto.LoginRequest;
import com.example.auth.model.User;
import com.example.auth.repository.UserRepository;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.crypto.password.PasswordEncoder;
import org.springframework.stereotype.Service;

@Service
public class AuthService {

    private final UserRepository userRepository;
    private final PasswordEncoder passwordEncoder;

    public AuthService(UserRepository userRepository, PasswordEncoder passwordEncoder) {
        this.userRepository = userRepository;
        this.passwordEncoder = passwordEncoder;
    }

    public AuthResponse register(LoginRequest request) {
        String normalizedEmail = request.email().trim().toLowerCase();
        if (userRepository.existsByEmail(normalizedEmail)) {
            throw new IllegalArgumentException("An account with this email already exists.");
        }
        String hashedPassword = passwordEncoder.encode(request.password());
        userRepository.save(new User(normalizedEmail, hashedPassword));
        return new AuthResponse("Account created successfully.", normalizedEmail);
    }

    public AuthResponse login(LoginRequest request) {
        String normalizedEmail = request.email().trim().toLowerCase();
        User user = userRepository.findByEmail(normalizedEmail)
                .orElseThrow(() -> new BadCredentialsException("Invalid email or password."));

        if (!passwordEncoder.matches(request.password(), user.getPasswordHash())) {
            throw new BadCredentialsException("Invalid email or password.");
        }

        // In production, generate and return a signed JWT or set an HttpOnly session cookie here.
        return new AuthResponse("Login successful.", user.getEmail());
    }
}

```

#### Controller & Global Error Handler (`AuthController.java` & `GlobalExceptionHandler.java`)

```java
package com.example.auth.controller;

import com.example.auth.dto.AuthResponse;
import com.example.auth.dto.LoginRequest;
import com.example.auth.service.AuthService;
import jakarta.validation.Valid;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/auth")
public class AuthController {

    private final AuthService authService;

    public AuthController(AuthService authService) {
        this.authService = authService;
    }

    @PostMapping("/register")
    public ResponseEntity<AuthResponse> register(@Valid @RequestBody LoginRequest request) {
        return ResponseEntity.status(HttpStatus.CREATED).body(authService.register(request));
    }

    @PostMapping("/login")
    public ResponseEntity<AuthResponse> login(@Valid @RequestBody LoginRequest request) {
        return ResponseEntity.ok(authService.login(request));
    }
}

```

```java
package com.example.auth.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.web.bind.MethodArgumentNotValidException;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

import java.util.HashMap;
import java.util.Map;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(MethodArgumentNotValidException.class)
    public ResponseEntity> handleValidation(MethodArgumentNotValidException ex) {
        Map<String, String> errors = new HashMap<>();
        ex.getBindingResult().getFieldErrors()
                .forEach(err -> errors.put(err.getField(), err.getDefaultMessage()));
        return ResponseEntity.badRequest().body(errors);
    }

    @ExceptionHandler(BadCredentialsException.class)
    public ResponseEntity> handleBadCredentials(BadCredentialsException ex) {
        return ResponseEntity.status(HttpStatus.UNAUTHORIZED)
                .body(Map.of("error", ex.getMessage()));
    }

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity> handleConflict(IllegalArgumentException ex) {
        return ResponseEntity.status(HttpStatus.CONFLICT)
                .body(Map.of("error", ex.getMessage()));
    }
}

```

---

### 2. Frontend: React Login Page (`LoginPage.jsx` & `LoginPage.css`)

#### `LoginPage.jsx`

```jsx
import React, { useState } from "react";
import "./LoginPage.css";

const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [showPassword, setShowPassword] = useState(false);
  const [fieldErrors, setFieldErrors] = useState({});
  const [status, setStatus] = useState({ type: "", message: "" });
  const [loading, setLoading] = useState(false);

  const validate = () => {
    const errors = {};
    if (!email.trim()) {
      errors.email = "Email is required.";
    } else if (!EMAIL_REGEX.test(email.trim())) {
      errors.email = "Please enter a valid email address.";
    }

    if (!password) {
      errors.password = "Password is required.";
    } else if (password.length < 8) {
      errors.password = "Password must be at least 8 characters.";
    }
    return errors;
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setStatus({ type: "", message: "" });

    const errors = validate();
    setFieldErrors(errors);
    if (Object.keys(errors).length > 0) return;

    setLoading(true);
    try {
      const response = await fetch("http://localhost:8080/api/auth/login", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email: email.trim(), password }),
      });

      const data = await response.json();

      if (!response.ok) {
        if (response.status === 400 && !data.error) {
          setFieldErrors(data);
        } else {
          setStatus({
            type: "error",
            message: data.error || "Unable to sign in. Please try again.",
          });
        }
        return;
      }

      setStatus({ type: "success", message: `Welcome back, ${data.email}` });
      setPassword("");
    } catch {
      setStatus({
        type: "error",
        message: "Network error. Please check your connection and try again.",
      });
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="auth-container">
      <section className="auth-card">
        <h1>Sign in</h1>
        <p className="auth-subtitle">Enter your email and password to continue.</p>

        <form onSubmit={handleSubmit} noValidate>
          <div className="form-group">
            <label htmlFor="email">Email</label>
            <input
              id="email"
              type="email"
              autoComplete="email"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="you@example.com"
              aria-invalid={Boolean(fieldErrors.email)}
            />
            {fieldErrors.email && <span className="field-error">{fieldErrors.email}</span>}
          </div>

          <div className="form-group">
            <label htmlFor="password">Password</label>
            <div className="password-wrap">
              <input
                id="password"
                type={showPassword ? "text" : "password"}
                autoComplete="current-password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Enter your password"
                aria-invalid={Boolean(fieldErrors.password)}
              />
              <button
                type="button"
                className="toggle-password"
                onClick={() => setShowPassword((prev) => !prev)}
                aria-label={showPassword ? "Hide password" : "Show password"}
              >
                {showPassword ? "Hide" : "Show"}
              </button>
            </div>
            {fieldErrors.password && <span className="field-error">{fieldErrors.password}</span>}
          </div>

          <button type="submit" className="submit-btn" disabled={loading}>
            {loading ? "Signing in..." : "Sign in"}
          </button>

          {status.message && (
            <p className={`status-msg ${status.type}`} role="alert">
              {status.message}
            </p>
          )}
        </form>
      </section>
    </main>
  );
}

```

#### `LoginPage.css`

```css
:root {
  --bg: #f4f6f5;
  --surface: #ffffff;
  --text: #2c3333;
  --muted: #6b7676;
  --border: #d9e0df;
  --accent: #52796f;
  --accent-hover: #3f6058;
  --error: #b85d5d;
}

.auth-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background-color: var(--bg);
  padding: 1.5rem;
  font-family: system-ui, -apple-system, sans-serif;
}

.auth-card {
  width: 100%;
  max-width: 400px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  padding: 2rem;
  box-shadow: 0 8px 24px rgba(44, 51, 51, 0.05);
  color: var(--text);
}

.auth-card h1 {
  margin: 0 0 0.35rem;
  font-size: 1.5rem;
}

.auth-subtitle {
  margin: 0 0 1.5rem;
  font-size: 0.9rem;
  color: var(--muted);
}

.form-group {
  margin-bottom: 1.15rem;
}

.form-group label {
  display: block;
  font-size: 0.85rem;
  font-weight: 500;
  margin-bottom: 0.35rem;
}

.form-group input {
  width: 100%;
  box-sizing: border-box;
  padding: 0.7rem 0.85rem;
  border: 1px solid var(--border);
  border-radius: 8px;
  font-size: 0.95rem;
  background: #fafbfb;
}

.form-group input:focus {
  outline: none;
  border-color: var(--accent);
  background: var(--surface);
}

.password-wrap {
  position: relative;
}

.toggle-password {
  position: absolute;
  right: 0.75rem;
  top: 50%;
  transform: translateY(-50%);
  border: none;
  background: none;
  color: var(--muted);
  font-size: 0.8rem;
  cursor: pointer;
}

.field-error {
  display: block;
  margin-top: 0.3rem;
  font-size: 0.8rem;
  color: var(--error);
}

.submit-btn {
  width: 100%;
  padding: 0.75rem;
  background: var(--accent);
  color: #ffffff;
  border: none;
  border-radius: 8px;
  font-size: 0.95rem;
  font-weight: 500;
  cursor: pointer;
}

.submit-btn:hover:not(:disabled) {
  background: var(--accent-hover);
}

.submit-btn:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}

.status-msg {
  margin-top: 1rem;
  font-size: 0.85rem;
  text-align: center;
}

.status-msg.error { color: var(--error); }
.status-msg.success { color: var(--accent); }

```

---

### 3. Test Cases

| ID | Scenario | Input | Expected Result |
| --- | --- | --- | --- |
| **TC-01** | Valid login | Registered email + matching password (`>= 8` chars) | `200 OK`; UI shows `"Welcome back, <email>"` and clears the password field. |
| **TC-02** | Wrong password | Registered email + incorrect password | `401 Unauthorized`; UI displays `"Invalid email or password."` |
| **TC-03** | Unregistered email | Valid format email not in DB + valid-length password | `401 Unauthorized`; same generic `"Invalid email or password."` message (no user enumeration). |
| **TC-04** | Empty email / password | `""`, `""` | Client blocks submit and displays inline errors under both fields. |
| **TC-05** | Invalid email format | `"user@invalid"`, `"Secret123!"` | Blocked on client (and returns `400 Bad Request` if sent directly via Postman/curl). |
| **TC-06** | Short password | `"user@example.com"`, `"12345"` | Blocked on client (`< 8` chars); returns `400 Bad Request` on direct API call. |
| **TC-07** | Case-insensitive email | `"USER@Example.com"` for `"user@example.com"` | Normalized to lowercase; login succeeds with `200 OK`. |
| **TC-08** | Backend unreachable | Valid form submitted with Spring Boot stopped | `catch` block triggers and displays `"Network error. Please check your connection and try again."` |

#### Quick JUnit 5 Unit Test (`AuthServiceTest.java`)

```java
package com.example.auth.service;

import com.example.auth.dto.AuthResponse;
import com.example.auth.dto.LoginRequest;
import com.example.auth.model.User;
import com.example.auth.repository.UserRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.security.authentication.BadCredentialsException;
import org.springframework.security.crypto.password.PasswordEncoder;

import java.util.Optional;

import static org.junit.jupiter.api.Assertions.*;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class AuthServiceTest {

    @Mock
    private UserRepository userRepository;

    @Mock
    private PasswordEncoder passwordEncoder;

    @InjectMocks
    private AuthService authService;

    @Test
    void login_ValidCredentials_ReturnsSuccess() {
        User user = new User("dev@example.com", "hashedPassword");
        when(userRepository.findByEmail("dev@example.com")).thenReturn(Optional.of(user));
        when(passwordEncoder.matches("StrongPass1!", "hashedPassword")).thenReturn(true);

        AuthResponse response = authService.login(new LoginRequest("DEV@example.com", "StrongPass1!"));

        assertEquals("Login successful.", response.message());
        assertEquals("dev@example.com", response.email());
    }

    @Test
    void login_WrongPassword_ThrowsBadCredentials() {
        User user = new User("dev@example.com", "hashedPassword");
        when(userRepository.findByEmail("dev@example.com")).thenReturn(Optional.of(user));
        when(passwordEncoder.matches("WrongPass1!", "hashedPassword")).thenReturn(false);

        assertThrows(BadCredentialsException.class,
                () -> authService.login(new LoginRequest("dev@example.com", "WrongPass1!")));
    }
}

```

If you'd like to extend this with **JWT token generation + Spring Security filter** or a **Node.js/Express + MongoDB** version, let me know!

**Comparison of Outputs:** Weak prompt response provided a basic login page with HTML, CSS, and JavaScript, but lacked backend integration, security measures, and detailed explanations. The strong prompt response offered a comprehensive solution with a secure backend using Spring Boot, password hashing, input validation, error handling, and a React frontend. It also included test cases and explanations for each section, ensuring a production-ready implementation.

# **4. AI Medical Information Assistant**

**Weak Prompt:** Tell me what disease I have.

**Weak Prompt Response:** I cannot tell you what disease you have. I don't have access to any medical records, diagnoses, or clinical test results for you (the only health-related item in your records is a student project/research reference on acne severity detection), and even if you share symptoms, an AI cannot diagnose a condition.

If you're experiencing symptoms or have test results you're worried about, a licensed physician or clinic can evaluate you properly—and if you'd like to share what prompted the question (for example, specific symptoms to prepare questions for a doctor, or general background on a condition), I can help with that.

**Strong Prompt:** You are a medical information assistant designed to provide general health information. When a user describes their symptoms, provide possible explanations for those symptoms without claiming a definitive diagnosis. Include guidance on when to seek professional medical advice and recommend consulting a healthcare provider for an accurate diagnosis. Ensure your responses are clear, concise, and prioritize the user's safety.

**Strong Prompt Response:** I'm ready to help with general health information. Whenever you're ready, share the symptoms you're experiencing—along with how long they've lasted and any relevant context—and I can outline possible general explanations without diagnosing.

If you ever develop severe or urgent warning signs (such as trouble breathing, chest pain, confusion, fainting, or high fever), please seek urgent or emergency medical care right away rather than waiting for an online response.

**Comparison of Outputs:** Strong prompt response provides a clear disclaimer about the limitations of AI in diagnosing medical conditions, emphasizes the importance of consulting a healthcare provider, and offers guidance on when to seek urgent care. The weak prompt response lacks these critical safety considerations and does not provide any actionable advice for the user.

# **5. AI Product Recommendation**

**Weak Prompt:** Suggest a good laptop.

**Weak Prompt Response:** For coding, local databases, and multitasking, aim for a Windows laptop with at least **16GB RAM**, a **512GB SSD**, and a **multi-core H-series or Core Ultra/Ryzen AI chip**. Here's a solid lineup across everyday value, business durability, and GPU-backed workloads.

### Business & Long-Session Durability

The Lenovo ThinkPad E14 (Intel Core 5 210H) pairs a **210H processor** and dual M.2 SSD slots in a **1.35 kg** chassis, though its 60Hz screen skips high-refresh smoothness.

The Lenovo ThinkPad E14 (Intel Core Ultra 5 226V) delivers **all-day battery efficiency** and Intel Arc 130V graphics at **1.32 kg**, trading off raw H-series wattage for cooler, quieter portability.

### Thin & Light Everyday Development

The Dell 14 Plus DB14255 packs a **2K IPS anti-glare screen**, **Ryzen AI 5 340**, and a **64Wh battery** into a light build, though its palm rest uses plastic rather than full metal.

The Acer Swift Pro (Intel Core Ultra 5 125H) combines a **14-core 125H CPU**, metal chassis, and **two full-function USB-C ports**, though onboard LPDDR5 memory isn't user-upgradable.

The ASUS Vivobook 14 (Ryzen AI 5 330) keeps weight low with a **Ryzen AI 5 330** and **65W Type-C charging**, making it a straightforward daily driver for web and backend work.

The Dell Inspiron 14 Plus 7441 stands out with a sharp **14-inch QHD+ (2560 x 1600) touchscreen** and **Snapdragon X Plus**, though ARM Windows can occasionally hit compatibility quirks with older x86 dev tools.

### Big-Screen & GPU-Assisted Workloads

The ASUS Vivobook 16 (Ryzen 5 150) gives you a spacious **16-inch FHD+ 16:10 display** for side-by-side IDE and terminal windows, though it's bulkier to carry around daily.

The ASUS Vivobook Pro 14 OLED adds a crisp **14-inch OLED screen** and dedicated **RTX 3050 graphics** for local ML workloads, though buyer reviews note shorter battery life than integrated-GPU models.

### Top Picks at a Glance

* **Best overall for coding & Linux/Windows dual-boot:** Go with the Lenovo ThinkPad E14 (Intel Core 5 210H) for its keyboard feel, H-series headroom, and second SSD slot.
* **Best value 14-inch all-rounder:** Pick the Dell 14 Plus DB14255 at **₹70,000** for a sharp 2K screen and solid battery life without overspending.
* **Best if you want a dedicated GPU:** Choose the ASUS Vivobook Pro 14 OLED if you run local CUDA/ML models alongside everyday coding.

**Strong Prompt:** You are a product advisor for a technology retail company. Your task is to recommend the best laptop for a customer based on their budget and their usage needs, which include programming, graphic design, and gaming. Provide a comparison table of at least three laptops that meet these criteria, including specifications, prices, and reasons for your recommendations. Ensure that all information is accurate and sourced from reliable data.

**Strong Prompt Response:** Since you didn't specify a fixed price ceiling, here are four laptops across **mid-range**, **upper-mid-range**, and **ultra-portable premium** budgets that handle heavy compiling, color-accurate graphic design, and modern 3D gaming.

### Why Each Model Fits Your Workflow

* **Best Value All-Rounder — Lenovo LOQ (i5-13450HX) (₹1,31,990):** Pairs an HX-series multi-core CPU with a **100% sRGB 144Hz panel** for reliable web/print color accuracy and smooth 1080p gaming, though buyer reviews note short battery life away from the wall.
* **Best Sweet-Spot Workstation — Acer Predator Helios Neo 16 (PHN16-72) (₹1,37,190):** Steps up to a **20-core i7-14700HX**, **8GB RTX 4060**, **1TB SSD**, and a sharp **16-inch 2560x1600 (500-nit, 100% sRGB)** screen that fits more code lines and design toolbars while keeping strong 1440p frame rates.
* **Best Future-Proof Upgradeability — Acer Predator Helios Neo 16 AI (PHN16-73) (₹2,19,990):** Brings **RTX 5060 (8GB GDDR7)** graphics, a **180Hz WQXGA 100% sRGB** display, and **dual SSD slots plus RAM expansion up to 32GB** for Docker containers, local ML models, and heavy 3D assets.
* **Best Portable Creator Rig — ASUS ROG Zephyrus G14 (2026) (₹2,90,990):** Combines **32GB RAM**, a **2TB SSD**, **Ryzen AI 9 465**, and a **3K OLED HDR** display inside a compact aluminum chassis if you carry your laptop daily and need top-tier color contrast.

**Comparison of Outputs:** The strong prompt response provides a detailed comparison of laptops tailored to the user's specific needs (programming, graphic design, and gaming), including specifications, prices, and reasons for recommendations. It also categorizes the laptops based on budget and performance, offering a clear rationale for each choice. The weak prompt response lacks specificity and does not provide a structured comparison or detailed reasoning for the recommendations.

# **6. AI Software Testing Assistant**

**Weak Prompt:** Generate test cases for this application.

**Weak Prompt Response:** Share the details of the application first—no spec, link, or code was included.

To generate targeted test cases, reply with:

1. **App type and stack:** Web, mobile, API, desktop, or CLI.
2. **Core flows or requirements:** Key user journeys, roles/permissions, business rules, and integrations.
3. **Scope and format:** Functional, boundary/negative, security, or regression; Markdown table, CSV, or Given/When/Then.

Example structure once you share the spec:

| ID | Module | Scenario | Preconditions | Steps | Expected Result | Priority |
| --- | --- | --- | --- | --- | --- | --- |
| TC-01 | Auth | Valid login | Active account exists | Enter valid credentials; submit | Redirects to dashboard; session created | High |

**Strong Prompt:** You are a QA engineer tasked with generating test cases for a web application that allows users to create and manage their personal to-do lists. The application includes features such as adding, editing, deleting tasks, and marking tasks as complete. Generate test cases that cover positive scenarios (e.g., successfully adding a task), negative scenarios (e.g., attempting to add a task without a title), and boundary scenarios (e.g., adding a task with the maximum allowed characters). Use the following test case template: Test Case ID, Description, Preconditions, Steps, Expected Result, Actual Result, Status. Provide at least one example test case for each scenario type.

**Strong Prompt Response:** 
| Test Case ID | Description | Preconditions | Steps | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- | --- | --- |
| TC-POS-01 | Positive: Add a new to-do task with valid title | User is on the to-do list web app; input field is visible | 1. Enter "Buy groceries" in the task input field. <br>2. Click **Add** (or press Enter). | Task "Buy groceries" appears in the list as incomplete; input clears. |  | Not Executed |
| TC-POS-02 | Positive: Edit an existing task title | At least one task ("Buy groceries") exists | 1. Click **Edit** on "Buy groceries". <br>2. Change text to "Buy groceries and fruit".<br>3. Save changes. | Task updates to "Buy groceries and fruit" and persists after page reload. |  | Not Executed |
| TC-POS-03 | Positive: Mark a task as complete and revert | At least one incomplete task exists | 1. Check the completion checkbox next to the task.<br>2. Uncheck the same checkbox. | Task shows completed styling/state on check, then returns to active on uncheck. |  | Not Executed |
| TC-POS-04 | Positive: Delete an existing task | At least one task exists | 1. Click **Delete** on the task.<br>2. Confirm if prompted. | Task is removed from the list and does not reappear after reload. |  | Not Executed |
| TC-NEG-01 | Negative: Reject adding a task with an empty title | User is on the to-do list page | 1. Leave the task input blank.<br>2. Click **Add** (or press Enter). | Submission is blocked; validation message is shown; no blank item is added. |  | Not Executed |
| TC-NEG-02 | Negative: Reject whitespace-only task title | User is on the to-do list page | 1. Enter spaces only (`"     "`).<br>2. Click **Add**. | Submission is blocked or trimmed to empty with validation error; no blank item added. |  | Not Executed |
| TC-NEG-03 | Negative: Reject saving empty edit on existing task | Task "Call Alex" exists | 1. Click **Edit** on "Call Alex".<br>2. Clear the title completely.<br>3. Click **Save**. | Save is prevented; error message appears; original title "Call Alex" remains. |  | Not Executed |
| TC-BND-01 | Boundary: Add a task at exact maximum character limit | Max title length is `N` characters (e.g., 255) | 1. Enter a string of exactly `N` characters.<br>2. Click **Add**. | Task is created with all `N` characters intact; layout does not break. |  | Not Executed |
| TC-BND-02 | Boundary: Handle task title exceeding maximum limit | Max title length is `N` characters | 1. Enter or paste `N + 1` characters into the input.<br>2. Attempt to save. | Input truncates at `N` characters or rejects submission with a length error. |  | Not Executed |
| TC-BND-03 | Boundary: Delete the last remaining task in the list | List contains exactly one task | 1. Click **Delete** on that task. | List becomes empty; empty-state message displays without errors. |  | Not Executed |

**Comparison of Outputs:** Weak prompt response requests more information before generating test cases, while the strong prompt response provides a comprehensive set of test cases covering positive, negative, and boundary scenarios for a to-do list application. The strong prompt response includes detailed steps, expected results, and a structured format that can be directly used for testing.