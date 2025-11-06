# Week 10: Neural Networks Quiz

## Overview

**File**: `week10-neural-networks-quiz.zip`  
**Format**: Canvas QTI 1.2  
**Questions**: 30 total  
**Question Types**: 
- Multiple Choice: 25 questions
- True/False: 5 questions

## Quiz Content Breakdown

### Questions 1-5: Basic Concepts
- Neural network advantages
- Activation functions
- Epochs, batches, and iterations
- Feature scaling importance

### Questions 6-10: Architecture
- Hidden layer configuration
- Output layer activations
- Neuron counts for classification
- ReLU mathematical definition
- Linear vs non-linear activations

### Questions 11-15: Training Process
- Backpropagation
- Optimizers (Adam vs SGD)
- max_iter parameter
- Learning rate
- Batch size trade-offs

### Questions 16-20: Regularization & Overfitting
- Alpha parameter (L2 regularization)
- Identifying overfitting
- Strategies to reduce overfitting
- Early stopping mechanism
- Validation set usage

### Questions 21-25: Data Preprocessing & Pipelines
- Data leakage prevention
- Correct preprocessing order
- Pipeline parameter notation
- Benefits of pipelines
- StandardScaler usage

### Questions 26-30: Advanced Topics
- When to use neural networks
- loss_curve_ interpretation
- Diagnosing training issues
- MLPRegressor for regression
- Model selection for interpretability

## Features

✅ **Detailed Feedback**: Every question includes explanatory feedback for both correct and incorrect answers

✅ **Canvas-Ready**: Direct import into Canvas LMS

✅ **Comprehensive Coverage**: Aligned with Week 10 study guide and learning objectives

✅ **Real-World Context**: Questions focus on practical understanding and application

## Import Instructions

1. **Log into Canvas** and navigate to your course
2. Go to **Quizzes** in the course navigation
3. Click **+ Quiz** button (or import existing quiz)
4. Click **⋮ (Options)** → **Import**
5. Select **QTI .zip file** as the import format
6. Click **Choose File** and select `week10-neural-networks-quiz.zip`
7. Click **Import**
8. Review and publish the quiz

## Quiz Settings (Recommended)

After import, configure these settings in Canvas:

- **Quiz Type**: Graded Quiz
- **Assignment Group**: Quizzes
- **Points**: 30 (1 point per question)
- **Time Limit**: 60 minutes (recommended)
- **Allowed Attempts**: 1
- **Show Correct Answers**: After submission (recommended)
- **Shuffle Answers**: Yes (recommended)
- **One Question at a Time**: Optional

## Question Point Values

All questions are worth 1 point each (default). You can adjust individual question values in Canvas after import if needed.

## Regenerating the Quiz

If you need to modify questions or regenerate the quiz:

```bash
cd /home/tim/Workspace/teaching/6521s26/week10-neural-networks
python3 generate_week10_quiz.py
```

The script will create a new `week10-neural-networks-quiz.zip` file.

## Topics Covered

Based on Week 10 Study Guide:
- Neural network fundamentals and architecture
- Activation functions (ReLU, sigmoid, tanh, softmax)
- Training process (forward/backward propagation)
- Epochs, batches, iterations, and learning rates
- MLPClassifier/MLPRegressor configuration
- Regularization and overfitting prevention
- Data preprocessing and pipelines
- Best practices and common pitfalls

## Difficulty Distribution

- **Easy** (10 questions): Basic definitions and concepts
- **Medium** (15 questions): Application and understanding
- **Hard** (5 questions): Advanced topics and problem-solving

## Alignment with Learning Objectives

This quiz assesses students' ability to:
1. ✅ Explain how neural networks learn through training iterations
2. ✅ Understand key concepts: epochs, batches, loss functions, optimization
3. ✅ Implement neural networks using scikit-learn
4. ✅ Configure network architectures and understand hidden layer impact
5. ✅ Evaluate neural network performance and diagnose training issues
6. ✅ Apply best practices for preprocessing, regularization, and tuning
7. ✅ Build production-ready ML workflows using pipelines

---

**Generated**: 2025-11-06  
**Course**: ISM 6251 - Machine Learning  
**Week**: 10 - Neural Networks
