import { useState } from "react";
import {
  Search,
  Leaf,
  FileText,
  ArrowRight,
  CheckCircle2,
  AlertCircle,
  Sparkles,
  ExternalLink,
  Loader2,
  ChevronDown,
  ChevronUp,
  ShieldCheck,
} from "lucide-react";

import "./App.css";

const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [question, setQuestion] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const [guidance, setGuidance] = useState(null);
  const [guidanceLoading, setGuidanceLoading] = useState(false);
  const [guidanceError, setGuidanceError] = useState("");

  const [showExplanation, setShowExplanation] = useState(false);

  const checkEligibility = async () => {
    if (!question.trim()) {
      setError("Please describe your situation first.");
      return;
    }

    setLoading(true);
    setError("");
    setResult(null);
    setGuidance(null);
    setGuidanceError("");
    setShowExplanation(false);

    try {
      const response = await fetch(`${API_BASE_URL}/ai/ask`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          question: question.trim(),
        }),
      });

      if (!response.ok) {
        throw new Error("Unable to connect to the eligibility service.");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(
        "Could not connect to the backend. Please make sure the FastAPI server is running."
      );
    } finally {
      setLoading(false);
    }
  };

  const exampleQuestion =
    "I am 58 years old and my wife is 62 years old. We are native residents of Madhya Pradesh. We have only daughters and no living son, and neither of us pays income tax.";

  const useExample = () => {
    setQuestion(exampleQuestion);
    setError("");
  };

  const viewApplicationGuidance = async (schemeId) => {
    setGuidanceLoading(true);
    setGuidanceError("");
    setGuidance(null);

    try {
      const response = await fetch(
        `${API_BASE_URL}/schemes/${schemeId}/application-guidance`
      );

      if (!response.ok) {
        throw new Error("Unable to load application guidance.");
      }

      const data = await response.json();
      setGuidance(data);

      setTimeout(() => {
        document
          .querySelector(".guidance-section")
          ?.scrollIntoView({
            behavior: "smooth",
            block: "start",
          });
      }, 100);
    } catch (err) {
      setGuidanceError(
        "Unable to load application guidance. Please try again."
      );
    } finally {
      setGuidanceLoading(false);
    }
  };

  const eligibleCount =
    result?.recommendations?.filter(
      (scheme) => scheme.eligibility_status === "eligible"
    ).length || 0;

  const incompleteCount =
    result?.recommendations?.filter(
      (scheme) => scheme.eligibility_status === "incomplete"
    ).length || 0;

  const startNewAssessment = () => {
    setResult(null);
    setQuestion("");
    setGuidance(null);
    setGuidanceError("");
    setError("");
    setShowExplanation(false);

    window.scrollTo({
      top: 0,
      behavior: "smooth",
    });
  };

  return (
    <div className="app">
      {/* NAVBAR */}
      <header className="navbar">
        <div className="brand">
          <div className="brand-logo">
            <Leaf size={30} strokeWidth={2.2} />
          </div>

          <div className="brand-text">
            <h1>
              Scheme<span>Saathi</span>
            </h1>
            <p>Your Guide to Government Schemes</p>
          </div>
        </div>

        <div className="status">
          <span className="status-dot"></span>
          <span>AI Eligibility Assistant</span>
        </div>
      </header>

      <main>
        {/* HERO */}
        {!result && (
          <section className="hero">
            <div className="hero-badge">
              <Sparkles size={16} />
              AI-powered government scheme discovery
            </div>

            <h2>
              Find government schemes
              <br />
              <span>you may be eligible for.</span>
            </h2>

            <p>
              Describe your situation in simple language. Our platform
              extracts your profile, checks official eligibility rules, and
              explains the result clearly.
            </p>

            <div className="search-card">
              <div className="search-header">
                <div className="search-title">
                  <Search size={20} />
                  Tell us about yourself
                </div>

                <button className="example-btn" onClick={useExample}>
                  Try an example
                </button>
              </div>

              <textarea
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Example: I am 35 years old, live in Madhya Pradesh, have one girl child born in 2010..."
                rows={6}
              />

              {error && (
                <div className="error-message">
                  <AlertCircle size={18} />
                  {error}
                </div>
              )}

              <button
                className="check-btn"
                onClick={checkEligibility}
                disabled={loading}
              >
                {loading ? (
                  <>
                    <Loader2 size={19} className="spin" />
                    Checking eligibility...
                  </>
                ) : (
                  <>
                    Check My Eligibility
                    <ArrowRight size={19} />
                  </>
                )}
              </button>

              <p className="privacy-note">
                Your information is used only to perform this eligibility
                assessment.
              </p>
            </div>
          </section>
        )}

        {/* RESULTS */}
        {result && (
          <section className="results-section">
            {/* ASSESSMENT HEADER */}
            <div className="results-heading">
              <div>
                <span className="section-label">ASSESSMENT RESULT</span>
                <h3>Government schemes for you</h3>
              </div>

              <div className="profile-summary">
                {result.extracted_profile?.age && (
                  <span>Age: {result.extracted_profile.age}</span>
                )}

                {result.extracted_profile?.state && (
                  <span>State: {result.extracted_profile.state}</span>
                )}
              </div>
            </div>

            {/* ASSESSMENT SUMMARY */}
            <div className="assessment-summary">
              <div className="summary-left">
                <div className="summary-icon">
                  <ShieldCheck size={22} />
                </div>

                <div>
                  <span className="summary-label">
                    Assessment summary
                  </span>

                  <h4>
                    {eligibleCount > 0
                      ? `You may be eligible for ${eligibleCount} scheme${
                          eligibleCount > 1 ? "s" : ""
                        }.`
                      : "We found schemes that need more information."}
                  </h4>

                  <p>
                    The eligibility engine checked your profile against the
                    available scheme rules. Results shown below are
                    preliminary and should be verified with the respective
                    government department.
                  </p>
                </div>
              </div>

              <div className="summary-stats">
                <div className="summary-stat eligible-stat">
                  <strong>{eligibleCount}</strong>
                  <span>Eligible</span>
                </div>

                <div className="summary-stat incomplete-stat">
                  <strong>{incompleteCount}</strong>
                  <span>Need info</span>
                </div>
              </div>
            </div>

            {/* AI EXPLANATION */}
            {result.answer && (
              <div className="explanation-card">
                <button
                  className="explanation-toggle"
                  onClick={() =>
                    setShowExplanation(!showExplanation)
                  }
                >
                  <div className="explanation-title">
                    <div className="answer-icon">
                      <Sparkles size={18} />
                    </div>

                    <div>
                      <strong>AI Assistant</strong>
                      <span>
                        {showExplanation
                          ? "Hide detailed explanation"
                          : "Read detailed explanation"}
                      </span>
                    </div>
                  </div>

                  {showExplanation ? (
                    <ChevronUp size={18} />
                  ) : (
                    <ChevronDown size={18} />
                  )}
                </button>

                {showExplanation && (
                  <div className="explanation-content">
                    <AIExplanation answer={result.answer} />
                  </div>
                )}
              </div>
            )}

            {/* SCHEME CARDS */}
            {result.recommendations?.length > 0 ? (
              <div className="scheme-grid">
                {result.recommendations.map((scheme) => (
                  <SchemeCard
                    key={scheme.scheme_id}
                    scheme={scheme}
                    onViewGuidance={viewApplicationGuidance}
                  />
                ))}
              </div>
            ) : (
              <div className="empty-result">
                <AlertCircle size={24} />

                <h4>No currently applicable schemes found</h4>

                <p>
                  Try providing more information about your age, state,
                  family, occupation, income, or other relevant details.
                </p>
              </div>
            )}

            {/* NEW SEARCH */}
            <div className="new-search">
              <button onClick={startNewAssessment}>
                Start a new assessment
                <ArrowRight size={16} />
              </button>
            </div>
          </section>
        )}

        {/* APPLICATION GUIDANCE */}
        {(guidance || guidanceLoading || guidanceError) && (
          <section className="guidance-section">
            <div className="guidance-card">
              <div className="guidance-header">
                <div>
                  <span className="section-label">
                    APPLICATION GUIDE
                  </span>

                  <h3>
                    {guidance?.scheme_name || "How to Apply"}
                  </h3>
                </div>

                <button
                  className="close-guidance"
                  onClick={() => {
                    setGuidance(null);
                    setGuidanceError("");
                  }}
                >
                  Close
                </button>
              </div>

              {guidanceLoading && (
                <div className="guidance-loading">
                  <Loader2 size={20} className="spin" />
                  Loading application guidance...
                </div>
              )}

              {guidanceError && (
                <div className="error-message">
                  <AlertCircle size={18} />
                  {guidanceError}
                </div>
              )}

              {guidance && !guidanceLoading && (
                <>
                  <div className="guidance-content">
                    <div className="guidance-column">
                      <h4>
                        <ArrowRight size={17} />
                        Application steps
                      </h4>

                      <div className="application-steps">
                        {guidance.application_steps?.map(
                          (step, index) => (
                            <div
                              className="application-step"
                              key={index}
                            >
                              <div className="application-step-number">
                                {index + 1}
                              </div>

                              <p>{step}</p>
                            </div>
                          )
                        )}
                      </div>
                    </div>

                    <div className="guidance-column">
                      <h4>
                        <FileText size={17} />
                        Required documents
                      </h4>

                      <div className="document-list">
                        {guidance.required_documents?.map(
                          (document, index) => (
                            <div
                              className="document-item"
                              key={index}
                            >
                              <CheckCircle2 size={16} />
                              <span>{document}</span>
                            </div>
                          )
                        )}
                      </div>
                    </div>
                  </div>

                  <div className="guidance-links">
                    {guidance.application_url && (
                      <a
                        href={guidance.application_url}
                        target="_blank"
                        rel="noreferrer"
                      >
                        Apply / Official Portal
                        <ExternalLink size={15} />
                      </a>
                    )}

                    {guidance.official_source && (
                      <a
                        href={guidance.official_source}
                        target="_blank"
                        rel="noreferrer"
                      >
                        Official Source
                        <ExternalLink size={15} />
                      </a>
                    )}
                  </div>
                </>
              )}
            </div>
          </section>
        )}

        {/* HOW IT WORKS */}
        {!result && (
          <section className="how-section">
            <span className="section-label">HOW IT WORKS</span>

            <h3>From your story to a clear answer</h3>

            <div className="steps">
              <Step
                number="01"
                title="Describe your situation"
                text="Tell the assistant about yourself using natural language."
              />

              <Step
                number="02"
                title="Eligibility engine"
                text="Your profile is checked against structured scheme rules."
              />

              <Step
                number="03"
                title="Understand your options"
                text="See eligibility, missing information, benefits and documents."
              />
            </div>
          </section>
        )}
      </main>

      {/* FOOTER */}
      <footer>
        <div>
          <strong>SchemeSaathi</strong>
          <span> • AI Government Scheme Access Platform</span>
        </div>

        <span>
          Eligibility assessments are preliminary and subject to official
          verification.
        </span>
      </footer>
    </div>
  );
}


/* =========================================================
   AI EXPLANATION
   ========================================================= */

function AIExplanation({ answer }) {
  const blocks = cleanAIAnswer(answer);

  return (
    <div className="ai-answer">
      <div className="ai-answer-header">
        <div className="ai-answer-brand">
          <div className="ai-answer-icon">
            <Sparkles size={17} />
          </div>

          <div>
            <strong>Eligibility explanation</strong>
            <span>Based on the information provided</span>
          </div>
        </div>
      </div>

      <div className="ai-explanation">
        {blocks.map((block, index) => {
          if (block.type === "heading") {
            return (
              <div className="ai-section-title" key={index}>
                {block.text}
              </div>
            );
          }

          if (block.type === "status") {
            return (
              <div className="ai-status-box" key={index}>
                <div className="ai-status-label">
                  Eligibility status
                </div>

                <span className="ai-status-value">
                  {block.text}
                </span>
              </div>
            );
          }

          if (block.type === "subheading") {
            return (
              <div className="ai-subheading" key={index}>
                {block.text}
              </div>
            );
          }

          if (block.type === "rule") {
            return (
              <div className="ai-bullet" key={index}>
                <CheckCircle2 size={15} />

                <span>
                  <strong>{block.rule}</strong>

                  {block.explanation
                    ? ` — ${block.explanation}`
                    : block.required
                    ? ` — ${block.required}`
                    : ""}
                </span>
              </div>
            );
          }

          if (block.type === "number") {
            return (
              <div className="ai-number-item" key={index}>
                <div className="ai-number">
                  {block.number}
                </div>

                <span>{block.text}</span>
              </div>
            );
          }

          if (block.type === "bullet") {
            return (
              <div className="ai-bullet" key={index}>
                <CheckCircle2 size={15} />
                <span>{block.text}</span>
              </div>
            );
          }

          if (block.type === "benefit") {
            return (
              <div className="ai-benefit" key={index}>
                <div className="ai-benefit-label">
                  Benefit
                </div>

                <p>{block.text}</p>
              </div>
            );
          }

          if (block.type === "document") {
            return (
              <div
                className="ai-bullet ai-document"
                key={index}
              >
                <FileText size={15} />
                <span>{block.text}</span>
              </div>
            );
          }

          if (block.type === "link") {
            return (
              <a
                key={index}
                className="ai-link"
                href={block.url}
                target="_blank"
                rel="noreferrer"
              >
                <span>{block.text}</span>
                <ExternalLink size={14} />
              </a>
            );
          }

          return (
            <p className="ai-paragraph" key={index}>
              {block.text}
            </p>
          );
        })}
      </div>
    </div>
  );
}


/* =========================================================
   AI RESPONSE CLEANER
   ========================================================= */

function cleanAIAnswer(answer) {
  if (!answer) {
    return [];
  }

  let text = String(answer);

  /* Decode escaped characters */
  text = text
    .replace(/\\r\\n/g, "\n")
    .replace(/\\n/g, "\n")
    .replace(/\\t/g, " ")
    .replace(/\\"/g, '"')
    .replace(/\\'/g, "'");

  /* Remove Markdown formatting */
  text = text
    .replace(/\*\*(.*?)\*\*/g, "$1")
    .replace(/__(.*?)__/g, "$1")
    .replace(/```(?:json|text|markdown)?/gi, "")
    .replace(/```/g, "")
    .replace(/`/g, "");

  /* Remove duplicated URLs */
  text = text.replace(
    /(https?:\/\/[^\s]+)\/(https?:\/\/[^\s]+)/gi,
    "$2"
  );

  /* Add line breaks before numbered items */
  text = text.replace(
    /\s+(?=\d+\.\s+)/g,
    "\n"
  );

  /* Add line breaks before common headings */
  const headings = [
  "Backend result",
  "Why the criteria are met",
  "Why you qualify",
  "What the scheme provides",
  "Scheme benefits",
  "Potential benefit",
  "Documents you will need",
  "Documents you may need",
  "Documents you would need",
  "How to apply",
  "Official source",
  "Official information",
  "What to do next",
  "Next steps",
  "Missing information needed",
  "Information still needed",
  "Summary for you",
];

  headings.forEach((heading) => {
    const escaped = heading.replace(
      /[.*+?^${}()|[\]\\]/g,
      "\\$&"
    );

    text = text.replace(
      new RegExp(
        `\\s+(?=${escaped}\\s*:?)`,
        "gi"
      ),
      "\n"
    );
  });

  /* Add line breaks before bullets */
  text = text.replace(
    /\s+(?=[-•]\s+)/g,
    "\n"
  );

  /* Normalize whitespace */
  text = text.replace(/[ \t]+/g, " ");
  text = text.replace(/\n{3,}/g, "\n\n");

  const rawLines = text
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean);

  const blocks = [];

  for (let i = 0; i < rawLines.length; i++) {
    let clean = rawLines[i].trim();

    /* Remove wrapping quotes */
    clean = clean.replace(/^["']+|["']+$/g, "");

    /* Remove Markdown heading markers */
    clean = clean.replace(/^#{1,6}\s*/, "");

    /* Remove remaining Markdown artifacts */
    clean = clean
      .replace(/\*\*/g, "")
      .replace(/__/g, "")
      .replace(/`/g, "");

    if (!clean) {
      continue;
    }


    /* =====================================================
       MARKDOWN TABLE
       ===================================================== */

    if (
      clean.startsWith("|") &&
      clean.endsWith("|")
    ) {
      const cells = clean
        .split("|")
        .slice(1, -1)
        .map((cell) => cell.trim());

      /* Ignore separator row */
      const isSeparator = cells.every((cell) =>
        /^:?-{2,}:?$/.test(cell)
      );

      if (isSeparator) {
        continue;
      }

      /* Detect table header */
      const lowerCells = cells.map((cell) =>
        cell.toLowerCase()
      );

      const isHeader =
        lowerCells.some((cell) =>
          cell.includes("rule")
        ) &&
        lowerCells.some((cell) =>
          cell.includes("required")
        );

      if (isHeader) {
        continue;
      }

      /*
        Expected structure:

        Rule
        What the rule required
        What the backend saw
        Explanation
      */

      if (cells.length >= 2) {
        const rule =
          cells[0] || "Requirement";

        const required =
          cells[1] || "";

        const explanation =
          cells[3] ||
          cells[2] ||
          "";

        blocks.push({
          type: "rule",
          rule: formatAIText(rule),
          required: formatAIText(required),
          explanation: formatAIText(
            explanation
          ),
        });

        continue;
      }
    }


    /* =====================================================
       SCHEME TITLE
       ===================================================== */

    if (
      /^\d+\.\s/.test(clean) &&
      /(?:yojana|scheme|pension)/i.test(clean)
    ) {
      blocks.push({
        type: "heading",
        text: clean.replace(
          /^\d+\.\s*/,
          ""
        ),
      });

      continue;
    }


    /* =====================================================
       BACKEND ELIGIBILITY RESULT
       ===================================================== */

    const statusMatch = clean.match(
      /^Backend result\s*:\s*(.*)$/i
    );

    if (statusMatch) {
      let status = statusMatch[1]
        .replace(/\*/g, "")
        .replace(/["']/g, "")
        .trim();

      if (/eligible/i.test(status)) {
        status = "Eligible";
      } else if (
        /incomplete|more information/i.test(status)
      ) {
        status = "More information needed";
      } else if (
        /not.?eligible/i.test(status)
      ) {
        status = "Not eligible";
      }

      blocks.push({
        type: "status",
        text: status,
      });

      continue;
    }


    /* =====================================================
       STANDALONE STATUS
       ===================================================== */

    if (
      /^\*?(eligible)\*?/i.test(clean) &&
      clean.length < 80
    ) {
      blocks.push({
        type: "status",
        text: "Eligible",
      });

      continue;
    }

    if (
      /^\*?(incomplete|more information needed)\*?/i.test(
        clean
      ) &&
      clean.length < 100
    ) {
      blocks.push({
        type: "status",
        text: "More information needed",
      });

      continue;
    }

    if (
      /^\*?(not eligible)\*?/i.test(clean) &&
      clean.length < 80
    ) {
      blocks.push({
        type: "status",
        text: "Not eligible",
      });

      continue;
    }


    /* =====================================================
       SECTION HEADINGS
       ===================================================== */

    const headingMatch = clean.match(
  /^(Why the criteria are met(?:\s*\(matched rules\))?|Why you qualify|What the scheme provides|Scheme benefits(?:\s*\([^)]*\))?|Potential benefit(?:\s*\([^)]*\))?|Documents you will need(?: to submit)?|Documents you may need|Documents you would need(?:\s*\([^)]*\))?|How to apply(?:\s*\([^)]*\))?|Official source(?: for more information)?|Official information|What to do next|Next steps|Missing information needed|Information still needed|Summary for you)\s*:?\s*(.*)$/i
);

    if (headingMatch) {
      const heading = normalizeHeading(
        headingMatch[1]
      );

      const remaining =
        headingMatch[2]?.trim();

      blocks.push({
        type: "subheading",
        text: heading,
      });

      if (remaining) {
  const cleanedRemaining = formatAIText(remaining);

  /*
    Ignore parenthetical qualifiers such as:
    "(if you later qualify)"
    "(once eligibility is confirmed)"
    "(subject to verification)"
    These are context labels, not actual content.
  */
  const isOnlyQualifier =
    /^\([^)]*\)$/i.test(cleanedRemaining);

  if (!isOnlyQualifier) {
    if (
      /^(what the scheme provides|potential benefit)/i.test(
        heading
      )
    ) {
      blocks.push({
        type: "benefit",
        text: cleanedRemaining,
      });
    } else {
      blocks.push({
        type: "paragraph",
        text: cleanedRemaining,
      });
    }
  }
}

      continue;
    }


    /* =====================================================
       NUMBERED LIST
       ===================================================== */

    const numberedMatch = clean.match(
      /^(\d+)\.\s+(.*)$/
    );

    if (numberedMatch) {
      blocks.push({
        type: "number",
        number: numberedMatch[1],
        text: formatAIText(
          numberedMatch[2]
        ),
      });

      continue;
    }


    /* =====================================================
       BULLET
       ===================================================== */

    const bulletMatch = clean.match(
      /^[-•]\s+(.*)$/
    );

    if (bulletMatch) {
      blocks.push({
        type: "bullet",
        text: formatAIText(
          bulletMatch[1]
        ),
      });

      continue;
    }


    /* =====================================================
       STANDALONE URL
       ===================================================== */

    const urlMatch = clean.match(
      /(https?:\/\/[^\s)]+)/i
    );

    if (
      urlMatch &&
      clean.length <=
        urlMatch[0].length + 90
    ) {
      blocks.push({
        type: "link",
        text:
          clean
            .replace(urlMatch[0], "")
            .replace(/[:\-]+$/, "")
            .trim() ||
          "Open official information",
        url: urlMatch[0],
      });

      continue;
    }


    /* =====================================================
       BENEFIT
       ===================================================== */

    if (
      /^(₹|\bbenefit\b|\bmonthly pension\b|\bamount\b|\bfinancial support\b)/i.test(
        clean
      )
    ) {
      blocks.push({
        type: "benefit",
        text: formatAIText(clean),
      });

      continue;
    }


    /* =====================================================
       DOCUMENT
       ===================================================== */

    if (
      /^(age proof|aadhaar|certificate|affidavit|photograph|relevant documents|bank account|land records)/i.test(
        clean
      )
    ) {
      blocks.push({
        type: "document",
        text: formatAIText(clean),
      });

      continue;
    }


    /* =====================================================
       NORMAL PARAGRAPH
       ===================================================== */

    blocks.push({
      type: "paragraph",
      text: formatAIText(clean),
    });
  }

  return blocks;
}


/* =========================================================
   TEXT HELPERS
   ========================================================= */

function normalizeHeading(text) {
  const value = text.trim();

  if (
    /^why the criteria are met/i.test(value)
  ) {
    return "Why you qualify";
  }

  if (
    /^why you qualify/i.test(value)
  ) {
    return "Why you qualify";
  }

 if (
  /^(what the scheme provides|scheme benefits)/i.test(value)
) {
  return "What the scheme provides";
}


  if (
    /^potential benefit/i.test(value)
  ) {
    return "Potential benefit";
  }

  if (
    /^documents you will need/i.test(value)
  ) {
    return "Documents you may need";
  }

  if (
    /^how to apply/i.test(value)
  ) {
    return "How to apply";
  }

  if (
    /^official source/i.test(value) ||
    /^official information/i.test(value)
  ) {
    return "Official information";
  }

  if (
    /^what to do next/i.test(value)
  ) {
    return "What to do next";
  }

  if (
    /^missing information needed/i.test(value) ||
    /^information still needed/i.test(value)
  ) {
    return "Information still needed";
  }

  if (
    /^summary for you/i.test(value)
  ) {
    return "Summary for you";
  }

  return value;
}


function formatAIText(text) {
  return String(text)
    .replace(/\s+/g, " ")
    .replace(
      /\s+([,.!?;:])/g,
      "$1"
    )
    .trim();
}


/* =========================================================
   SCHEME CARD
   ========================================================= */

function SchemeCard({
  scheme,
  onViewGuidance,
}) {
  const isEligible =
    scheme.eligibility_status ===
    "eligible";

  const isIncomplete =
    scheme.eligibility_status ===
    "incomplete";

  return (
    <article className="scheme-card">
      <div className="scheme-top">
        <div
          className={`scheme-icon ${
            isEligible
              ? "success-icon"
              : "warning-icon"
          }`}
        >
          {isEligible ? (
            <CheckCircle2 size={23} />
          ) : (
            <AlertCircle size={23} />
          )}
        </div>

        <span
          className={`eligibility-badge ${
            isEligible
              ? "eligible"
              : "incomplete"
          }`}
        >
          {isEligible
            ? "Eligible"
            : isIncomplete
            ? "More information needed"
            : "Assessment"}
        </span>
      </div>

      <h4>{scheme.scheme_name}</h4>

      <div className="scheme-meta">
        <span>{scheme.category}</span>
        <span>{scheme.ministry}</span>
      </div>

      {isEligible && (
        <div className="score">
          <span>Eligibility match</span>

          <strong>
            {Math.round(
              (scheme.score || 0) * 100
            )}
            %
          </strong>
        </div>
      )}

      {scheme.matched_rule_details?.length >
        0 && (
        <div className="details-block">
          <h5>
            <CheckCircle2 size={16} />
            Why you match
          </h5>

          {scheme.matched_rule_details
            .slice(0, 4)
            .map((item, index) => (
              <div
                className="detail-row"
                key={index}
              >
                <CheckCircle2 size={15} />

                <span>
                  {typeof item === "string"
                    ? item
                    : item.description ||
                      item.reason ||
                      `${item.field} ${item.operator} ${item.expected}`}
                </span>
              </div>
            ))}
        </div>
      )}

      {scheme.missing_fields?.length >
        0 && (
        <div className="details-block missing">
          <h5>
            <AlertCircle size={16} />
            Information needed
          </h5>

          <div className="missing-list">
            {scheme.missing_fields.map(
              (field) => (
                <span key={field}>
                  {formatFieldName(field)}
                </span>
              )
            )}
          </div>
        </div>
      )}

      {scheme.benefits && (
        <div className="benefit-box">
          <strong>Benefits</strong>

          {typeof scheme.benefits ===
          "string" ? (
            <p>
              {scheme.benefits}
            </p>
          ) : (
            <div className="benefit-content">
              {scheme.benefits
                ?.description && (
                <p>
                  {
                    scheme.benefits
                      .description
                  }
                </p>
              )}

              {scheme.benefits
                ?.monthly_pension && (
                <p>
                  <strong>
                    Monthly pension:
                  </strong>{" "}
                  ₹
                  {
                    scheme.benefits
                      .monthly_pension
                  }
                </p>
              )}

              {scheme.benefits
                ?.amount && (
                <p>
                  <strong>
                    Amount:
                  </strong>{" "}
                  ₹
                  {
                    scheme.benefits.amount
                  }
                </p>
              )}

              {scheme.benefits
                ?.frequency && (
                <p>
                  <strong>
                    Frequency:
                  </strong>{" "}
                  {
                    scheme.benefits
                      .frequency
                  }
                </p>
              )}
            </div>
          )}
        </div>
      )}

      <div className="card-actions">
        <button
          className="guidance-btn"
          onClick={() =>
            onViewGuidance(
              scheme.scheme_id
            )
          }
        >
          <FileText size={15} />
          How to Apply
        </button>

        <a
          href={
            scheme.application_url ||
            scheme.official_source
          }
          target="_blank"
          rel="noreferrer"
        >
          Official information
          <ExternalLink size={15} />
        </a>
      </div>
    </article>
  );
}


/* =========================================================
   FIELD LABELS
   ========================================================= */

function formatFieldName(field) {
  const labels = {
    government_employee:
      "Government employee status",

    government_pensioner:
      "Government pensioner status",

    government_pension_monthly:
      "Government pension amount",

    government_pension_category:
      "Government pension category",

    institutional_landholder:
      "Institutional landholder status",

    landholding_status:
      "Landholding status",

    professional_practice:
      "Professional practice status",

    constitutional_post_holder:
      "Constitutional post status",

    girl_child_birth_date:
      "Girl child birth date",

    girl_is_first_delivery:
      "First delivery status",

    number_of_children:
      "Number of children",

    family_planning_status:
      "Family planning status",

    spouse_age:
      "Spouse age",

    has_living_son:
      "Living son status",

    income_tax_payer:
      "Income-tax payer status",
  };

  return (
    labels[field] ||
    field.replaceAll("_", " ")
  );
}


/* =========================================================
   HOW IT WORKS
   ========================================================= */

function Step({
  number,
  title,
  text,
}) {
  return (
    <div className="step">
      <div className="step-number">
        {number}
      </div>

      <div>
        <h4>{title}</h4>
        <p>{text}</p>
      </div>
    </div>
  );
}
export default App;