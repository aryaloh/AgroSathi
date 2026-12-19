\# 🌱 AgroSathi – Generative AI Farming Assistant



\*\*Created by:\*\* Arya Loh  

\*\*Class:\*\* G-11 AI  

\*\*Location:\*\* Rajkot, Gujarat, India



\## 1. Project Overview



AgroSathi is an AI-powered farming assistant designed to support small-scale farmers in Gujarat. It provides simple, practical and accessible agricultural guidance using Generative AI.



The project focuses on helping groundnut farmers understand sustainable farming practices, water conservation and soil health.



\## 2. Problem Statement



Farmers in the Rajkot region face challenges such as unpredictable rainfall, water scarcity, declining soil health and difficulty accessing reliable agricultural guidance.



AgroSathi aims to make farming information easier to understand and access.



\## 3. Technology Used



\- Python

\- Streamlit

\- Google Gemini API

\- Generative AI

\- Google GenAI Python SDK



\## 4. Main Features



\- AI-generated agricultural advice.

\- English, Gujarati and Hindi language support.

\- Water conservation recommendations.

\- Soil health and sustainable farming guidance.

\- Structured responses with four sections:

&#x20; 1. Understanding the Problem

&#x20; 2. Recommended Actions

&#x20; 3. How These Actions Help

&#x20; 4. Important Precautions

\- Input validation for empty questions and missing API keys.



\## 5. Model and Prompt Configuration



\*\*Model:\*\* gemini-3.5-flash-lite  

\*\*Temperature:\*\* 0.4  

\*\*Maximum output tokens:\*\* 800



The prompt instructs the AI to:

\- Give simple and practical advice.

\- Avoid inventing government schemes.

\- Avoid unsupported statistics and guaranteed results.

\- Avoid guessing fertilizer quantities or pesticide dosages.

\- Consider rainfall, soil moisture and local conditions.

\- Recommend local agricultural expert guidance when needed.



\## 6. Testing and Validation



The application was tested using the following checks:



| Test | Result |

|---|---|

| English response | Passed |

| Gujarati response | Passed |

| Hindi response | Passed |

| Empty question validation | Passed |

| Missing API key validation | Passed |

| Structured response format | Passed |



\### Model Experimentation



Different temperature and output-token settings were tested.



\- Temperature testing showed variations in wording and response style.

\- A very low token limit caused incomplete responses.

\- A higher token limit allowed more complete explanations.

\- Temperature 0.4 and an output limit of 800 tokens were selected for the application.



\### Validation Summary



The responses were checked for relevance, clarity, language support and practical usefulness.



The application generated regionally relevant suggestions for groundnut farming in Rajkot. However, AI-generated agricultural information is not independently verified scientific advice. Farmers should consult local agricultural experts before making important farming decisions.



\## 
## Live Application

AgroSathi is deployed on Streamlit Community Cloud.

**Live App:** https://agrosathi-wc4iugrcnzbboctqqj7erw.streamlit.app/
