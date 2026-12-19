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
## Regional Prompt Testing and Model Validation

AgroSathi was tested using five different agricultural prompts from different regions to evaluate its accuracy, usefulness, regional relevance, clarity, and safety.

### 1. Regional Testing Results

| Test | Region | Crop | Main Challenge | Result |
|---|---|---|---|---|
| 1 | Northern Ghana | Maize | Irregular rainfall and soil moisture conservation | Pass |
| 2 | Saskatchewan, Canada | Wheat | Wind and water erosion | Pass |
| 3 | Maharashtra, India | Cotton | Insect pest management | Pass |
| 4 | Western Kenya | Cassava | Soil fertility and crop health | Pass |
| 5 | Rajkot, Gujarat, India | Groundnut | Soil health and nutrient management | Pass |

### 2. Evaluation of Model Responses

**Test 1 – Maize farming in northern Ghana**

- Suggested mulching, minimum tillage, earth bunds, zai pits, and legume intercropping.
- Explained how these practices help conserve soil moisture.
- Improvement identified: Explain that zai pits and intercropping may not suit every field and require local assessment.

**Test 2 – Wheat farming in Saskatchewan, Canada**

- Suggested conservation tillage, crop residues, cover crops, shelterbelts, and crop rotation.
- Explained how these practices help reduce soil erosion.
- Improvement identified: Include more specific water-runoff management and consider Saskatchewan's short growing season when recommending cover crops.

**Test 3 – Cotton farming in Maharashtra, India**

- Suggested crop monitoring, sticky traps, pheromone traps, handpicking, and beneficial insects.
- Followed an Integrated Pest Management approach.
- Improvement identified: Clarify that traps are often used for monitoring and that trap effectiveness depends on the target pest.

**Test 4 – Cassava farming in western Kenya**

- Suggested compost, farmyard manure, crop rotation, and legume intercropping.
- Explained how organic matter can improve soil structure and moisture retention.
- Improvement identified: Explain nutrient removal during harvesting and possible competition between cassava and intercrops.

**Test 5 – Groundnut farming in Rajkot, Gujarat**

- Suggested soil testing, organic matter management, crop rotation, and responsible fertilizer use.
- Recommended consulting local agricultural experts.
- Improvement identified: Explain nutrient management more precisely and improve heading formatting.

### 3. Comparison with Trusted Agricultural Sources

The model's suggestions were compared with published agricultural guidance:

1. **Ghana – Sustainable Maize Production:** The CGIAR guide supports minimum tillage, residue management, and land preparation across slopes.
   Source: https://cgspace.cgiar.org/server/api/core/bitstreams/40fbec24-8696-4f7d-b2d1-f6ade042ac7a/content

2. **Canada – Soil Conservation:** The Government of Saskatchewan explains the importance of soil cover, crop residues, reduced soil disturbance, and shelterbelts.
   Source: https://www.saskatchewan.ca/business/agriculture-natural-resources-and-industry/agribusiness-farmers-and-ranchers/crops-and-irrigation/organic-crops/organic-crop-production-soil-conservation-practices

3. **India – Cotton IPM:** The National Institute of Plant Health Management provides guidance on pest monitoring, pheromone traps, sticky traps, and integrated pest management.
   Source: https://niphm.gov.in/IPMPackages/Cotton.pdf

4. **Kenya – Cassava Production:** Infonet Biovision supports organic manure, mulching, crop rotation, and suitable legume intercropping for cassava.
   Source: https://www.infonet-biovision.org/node/28280

5. **Gujarat – Groundnut Production:** Junagadh Agricultural University provides region-specific groundnut cultivation and nutrient-management recommendations for South Saurashtra.
   Source: https://www.jau.in/index.php/research-stations/research-stations/main-oilseeds-research-station-junagadh

### 4. Model Validation Findings

The five tests showed that AgroSathi could generate structured and relevant farming advice for different crops and regions.

The following improvements were identified:

- Improve regional context instead of repeatedly referring to Gujarat.
- Avoid recommending farming practices without considering local soil and climate conditions.
- Explain limitations and possible disadvantages of suggested practices.
- Distinguish pest monitoring from actual pest control.
- Avoid unsupported statistics and specific fertilizer quantities.
- Improve heading formatting and remove irrelevant recommendations.

### 5. Final Validation Conclusion

AgroSathi successfully completed all five regional prompt tests. Its responses followed a consistent four-section structure:

1. Understanding the Problem
2. Recommended Actions
3. How These Actions Help
4. Important Precautions

The testing process helped identify areas for improvement in regional relevance, accuracy, clarity, and practical usefulness.

All AI-generated farming recommendations should be checked against trusted agricultural sources and local expert advice before implementation.
## Screenshots and Application Demonstration

The following screenshots demonstrate AgroSathi's user interface, language selection, farming question input, and AI-generated farming recommendations.

### 1. Application Interface

![AgroSathi Application Interface](Screenshot%202026-12-20%20020718.png)

### 2. Language Selection and User Input

![Language Selection](Screenshot%202026-12-20%20020730.png)

### 3. AI-Generated Farming Advice

![Farming Advice](Screenshot%202026-12-20%20020737.png)

### 4. Application Interaction

![Application Interaction](Screenshot%202026-12-20%20020822.png)

### 5. Additional Application Screenshots

![AgroSathi Demonstration](Screenshot%202026-12-20%20020829.png)

![AgroSathi Demonstration](Screenshot%202026-12-20%20022511.png)

![AgroSathi Demonstration](Screenshot%202026-12-20%20022709.png)

![AgroSathi Demonstration](Screenshot%202026-12-20%20022716.png)

![AgroSathi Demonstration](Screenshot%202026-12-20%20022723.png)
## Model Experimentation and Optimization

AgroSathi was tested using different Gemini model settings to identify a suitable balance between response quality, clarity, and response length.

### 1. Parameter Experimentation

Six experiments were conducted using a common farming prompt about groundnut farming in Rajkot and water conservation.

| Experiment | Temperature | Maximum Output Tokens |
|---|---:|---:|
| 1 | 0.2 | 500 |
| 2 | 0.7 | 500 |
| 3 | 1.0 | 500 |
| 4 | 0.4 | 150 |
| 5 | 0.4 | 500 |
| 6 | 0.4 | 900 |

### 2. Observations

- **Temperature:** Different temperatures changed the wording, order, and examples in the responses. Higher temperature did not consistently improve accuracy.
- **Short responses:** The 150-token setting produced an incomplete response.
- **Medium responses:** The 500-token setting provided useful explanations but sometimes limited detail.
- **Longer responses:** The 900-token setting allowed more explanation, although some answers contained more detail than necessary.

### 3. Final Model Settings

The following settings were selected for the final AgroSathi application:

- Model: Gemini 3.5 Flash Lite
- Temperature: 0.4
- Maximum output tokens: 800

These settings were selected to provide structured, readable farming advice while reducing the risk of responses being cut off.

### 4. Feedback and Validation Checklist

The following checklist was used to evaluate the generated responses:

- [x] Advice is relevant to the crop and farming problem.
- [x] Recommendations are explained clearly.
- [x] Responses follow a structured format.
- [x] Unsupported statistics are avoided.
- [x] Fertilizer quantities and pesticide dosages are not guessed.
- [x] Local agricultural expert advice is recommended.
- [x] Important farming precautions are included.
- [x] Regional relevance is evaluated.
- [x] Responses are compared with trusted agricultural sources.
- [x] Improvements are identified after testing.

### 5. Prompt Optimization

The original prompt was improved by adding instructions to:

- Avoid inventing government schemes or guaranteed results.
- Avoid unsupported statistics and exact percentage claims.
- Avoid guessing fertilizer quantities or pesticide dosages.
- Consider rainfall, soil moisture, and local conditions.
- Recommend soil testing and consultation with local agricultural experts.

### 6. Conclusion

Experimentation helped identify suitable model settings and improve the quality of farming recommendations. AgroSathi uses a temperature of 0.4 and an output limit of 800 tokens to generate practical, structured advice.

Model outputs are not guaranteed to be correct and should be independently checked before farmers make important decisions.
