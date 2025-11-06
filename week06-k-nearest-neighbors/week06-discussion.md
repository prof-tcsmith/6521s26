Week 6 Discussion: Evaluating Classification Model Performance
Understanding Business Tradeoffs in Model Evaluation

 
Discussion Overview

Objective: Analyze a classification model’s performance through the lens of business context, understanding the tradeoffs between different evaluation metrics.

Instructions: 

0. Review Classification Metrics Scenarios file (it provides many examples of assessing confusion matrices)

1. Choose ONE scenario from the five options below

2. Analyze the confusion matrix provided for that scenario

3. Write a substantive response (300-500 words) addressing all the discussion questions

4. Respond to at least TWO classmates who chose different scenarios (100-200 words each)

 
Scenario Selection

Choose ONE of the following scenarios to analyze (choose one that hasn't been covered by other students, or was covered very little):
Scenario A: Hospital Readmission Prediction
Links to an external site.
Business Context
Links to an external site.

A hospital developed a machine learning model to predict which patients are at high risk of being readmitted within 30 days of discharge. Patients flagged as “high risk” are enrolled in a follow-up care program that includes: - Weekly phone check-ins from nurses - Home health visits - Medication management support - Priority access to outpatient appointments

Cost of Follow-up Program: $800 per patient Cost of Readmission: $12,000 per patient (average) Patient Population: 5,000 discharged patients per month
Model Performance
Links to an external site.

The model was tested on 10,000 recent patients. Here are the results:
		Predicted
	Not Readmitted 	Readmitted
Actual 	Not Readmitted 	8,100 	500
Readmitted 	300 	1,100

Calculated Metrics: - Accuracy: (8,100 + 1,100) / 10,000 = 92.0% - Precision: 1,100 / 1,600 = 68.75% - Recall: 1,100 / 1,400 = 78.57% - F1-Score: 2 × (0.6875 × 0.7857) / (0.6875 + 0.7857) = 73.33%
Scenario B: Employee Attrition (Turnover) Prediction
Links to an external site.
Business Context
Links to an external site.

A large tech company uses a machine learning model to predict which employees are likely to leave the company in the next 6 months. Employees predicted to leave are offered: - Retention bonuses ($5,000-$15,000) - Career development opportunities - Flexible work arrangements - Priority consideration for internal transfers

Cost of Retention Package: $10,000 per employee (average) Cost of Employee Turnover: $75,000 per employee (recruiting, training, lost productivity) Employee Population: 8,000 employees
Model Performance
Links to an external site.

The model was validated on 5,000 employees. Here are the results:
		Predicted
	Will Stay 	Will Leave
Actual 	Will Stay 	3,900 	350
Will Leave 	200 	550

Calculated Metrics: - Accuracy: (3,900 + 550) / 5,000 = 89.0% - Precision: 550 / 900 = 61.11% - Recall: 550 / 750 = 73.33% - F1-Score: 2 × (0.6111 × 0.7333) / (0.6111 + 0.7333) = 66.67%
Scenario C: Manufacturing Defect Detection
Links to an external site.
Business Context
Links to an external site.

A semiconductor manufacturing plant uses computer vision and machine learning to detect defective chips on the production line. Chips flagged as “defective” are: - Removed from the production line - Sent to quality control for manual inspection - Scrapped if confirmed defective - Returned to production if false alarm

Cost of Manual Inspection: $50 per chip Cost of Defective Chip Reaching Customer: $10,000 per chip (warranty claims, recalls, reputation damage) Production Volume: 100,000 chips per day Typical Defect Rate: 2%
Model Performance
Links to an external site.

The model was tested on 20,000 chips. Here are the results:
		Predicted
	Good 	Defective
Actual 	Good 	19,200 	400
Defective 	20 	380

Calculated Metrics: - Accuracy: (19,200 + 380) / 20,000 = 97.9% - Precision: 380 / 780 = 48.72% - Recall: 380 / 400 = 95.0% - F1-Score: 2 × (0.4872 × 0.95) / (0.4872 + 0.95) = 64.31%
Scenario D: Student At-Risk Identification
Links to an external site.
Business Context
Links to an external site.

A university uses a predictive model to identify students at risk of failing or dropping out. The model analyzes: - Attendance patterns - Assignment submission rates - Midterm grades - Engagement with online learning materials

Students identified as “at-risk” receive: - Academic advisor outreach - Tutoring services - Study skills workshops - Mental health resources

Cost of Intervention Program: $500 per student Cost of Student Dropout: $0 (to university, but significant to student) Student Population: 15,000 undergraduate students Typical At-Risk Rate: 12%
Model Performance
Links to an external site.

The model was validated on 3,000 students. Here are the results:
		Predicted
	Not At-Risk 	At-Risk
Actual 	Not At-Risk 	2,400 	240
At-Risk 	120 	240

Calculated Metrics: - Accuracy: (2,400 + 240) / 3,000 = 88.0% - Precision: 240 / 480 = 50.0% - Recall: 240 / 360 = 66.67% - F1-Score: 2 × (0.50 × 0.6667) / (0.50 + 0.6667) = 57.14%
Scenario E: Insurance Fraud Detection
Links to an external site.
Business Context
Links to an external site.

An auto insurance company uses machine learning to flag potentially fraudulent claims for investigation. The model analyzes: - Claim amount and patterns - Claimant history - Accident details and consistency - External data sources

Claims flagged as “suspicious” trigger: - Full fraud investigation (special investigators) - Delayed claim processing - Additional documentation requests

Cost of Fraud Investigation: $2,500 per claim Cost of Paying Fraudulent Claim: $25,000 per claim (average) Monthly Claims Volume: 10,000 claims Typical Fraud Rate: 3%
Model Performance
Links to an external site.

The model was tested on 5,000 claims. Here are the results:
		Predicted
	Legitimate 	Fraudulent
Actual 	Legitimate 	4,700 	150
Fraudulent 	15 	135

Calculated Metrics: - Accuracy: (4,700 + 135) / 5,000 = 96.7% - Precision: 135 / 285 = 47.37% - Recall: 135 / 150 = 90.0% - F1-Score: 2 × (0.4737 × 0.90) / (0.4737 + 0.90) = 62.21%
Discussion Questions

For your chosen scenario, address ALL of the following questions in your initial post:
1. False Positive vs. False Negative Analysis
Links to an external site.

    Identify and explain what constitutes a False Positive (FP) and False Negative (FN) in your scenario
    Calculate the costs: What is the business cost of each type of error?
    Which error is more costly in this context? Justify your answer with both quantitative (cost) and qualitative (other impacts) reasoning

2. Metric Evaluation and Prioritization
Links to an external site.

Evaluate each of the four metrics for your scenario:

    Accuracy: Is this a useful metric for your scenario? Why or why not? Consider class imbalance.
    Precision: What does precision tell you in this business context? How important is it?
    Recall: What does recall tell you in this business context? How important is it?
    F1-Score: Does F1-Score appropriately balance the tradeoffs in your scenario?

Rank the four metrics from most important to least important for your scenario and explain your ranking.
3. Model Performance Assessment
Links to an external site.

    Is this model performing well enough to deploy in production? Why or why not?
    What would be the total cost impact if this model were deployed as-is? (Calculate based on the costs provided)
    Compare this to a baseline approach (e.g., no model, or always predict the majority class)

4. Recommendations for Improvement
Links to an external site.

    Should the decision threshold be adjusted? (Currently at 0.5 by default)
        If you want to reduce FPs, which direction should you move the threshold?
        If you want to reduce FNs, which direction should you move the threshold?
        What threshold would you recommend for this scenario?
    What other improvements could enhance model performance or reduce business costs?
    Are there additional data sources or features that might help?
