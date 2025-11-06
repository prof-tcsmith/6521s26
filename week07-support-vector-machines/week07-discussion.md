Week 7 Discussion: Support Vector Machines in Business Applications

 
Discussion Prompt

This week we explored Support Vector Machines (SVM), a powerful supervised learning algorithm that excels at classification tasks. SVMs are widely used across industries for applications ranging from fraud detection to medical diagnosis to customer churn prediction.

For this discussion, select ONE of the three questions below and provide a thoughtful response (200-300 words). Then, respond to at least one classmate who chose a different question than you did.
Discussion Questions
Instructions

Choose ONE question below to answer. Make sure to respond to a classmate who chose a different question than you.
Question 1: The Cost of Being Wrong
Healthcare Scenario

You’re the Chief Data Officer at a healthcare technology company developing an AI system to flag potential cancer diagnoses from medical imaging. Your team is debating between two SVM models for production:

Model A: - 92% accuracy - Catches 95% of cancer cases (high recall) - Flags 15% of healthy patients for follow-up (false positives)

Model B: - 94% accuracy - Catches 85% of cancer cases (lower recall) - Only flags 5% of healthy patients unnecessarily (fewer false positives)

Discussion Questions:

    Which model would you recommend deploying and why?
    How would you explain your decision to non-technical executives?
    What business and ethical factors should influence this decision beyond just accuracy?
    How might the “cost” of false positives vs. false negatives differ in this context compared to spam detection?

Question 2: The Black Box Problem
Finance Scenario

SVMs, especially those using RBF (radial basis function) kernels, can be highly accurate but are often criticized as “black box” models—it’s difficult to explain exactly why a particular prediction was made. Linear models like logistic regression are more interpretable but may be less accurate.

Your company is building a loan approval system. Regulatory requirements mandate that you must be able to explain to applicants why they were denied credit.

Discussion Questions:

    How would you balance the trade-off between model accuracy and interpretability?
    Should you sacrifice 3-5% accuracy to use a more explainable model? Why or why not?
    What business risks does the “black box” nature of complex SVMs introduce?
    How might you address transparency concerns while still using SVM?
    Are there industries or applications where interpretability matters more or less?

Question 3: When Good Models Go Bad
E-commerce Scenario

You’re a data scientist at an e-commerce company. Six months ago, you deployed an SVM model to detect fraudulent transactions with 93% accuracy. It’s been working great—until last month, when accuracy suddenly dropped to 78%. Customer complaints are rising because legitimate transactions are being blocked.

Investigation reveals that fraudsters have adapted their tactics: they’re now making smaller purchases, using gift card balances, and mimicking legitimate customer behavior patterns more closely.

Discussion Questions:

    Why did your once-accurate model start failing? What does this tell you about machine learning models in production?
    What strategies could you implement to detect when model performance degrades?
    Should you have anticipated this problem during the initial model development? How?
    How would you explain to your CEO why a “93% accurate” model needs to be continuously maintained?
    What does this scenario teach us about the difference between developing a model and maintaining it in production?

Discussion Guidelines
Your Initial Post Should:

✓ Clearly state which question you selected

✓ Provide a well-reasoned response (200-300 words)

✓ Reference concepts from this week’s materials (even though this is conceptual, not technical)

✓ Consider multiple perspectives (technical, business, ethical)

✓ Include specific examples or scenarios where relevant
Your Peer Response Should:

✓ Engage thoughtfully with your classmate’s ideas

✓ Offer a different perspective or build on their arguments

✓ Ask clarifying questions that deepen the discussion

✓ Be respectful and professional