#!/usr/bin/env python3
"""
Generate Week 10 Neural Networks Quiz in Canvas QTI Format
30 questions with detailed feedback
"""

import xml.etree.ElementTree as ET
from xml.dom import minidom
import uuid
import os
import zipfile

def create_qti_quiz():
    """Create Canvas QTI 1.2 format quiz XML"""

    # Root element
    questestinterop = ET.Element('questestinterop')
    questestinterop.set('xmlns', 'http://www.imsglobal.org/xsd/ims_qtiasiv1p2')
    questestinterop.set('xmlns:xsi', 'http://www.w3.org/2001/XMLSchema-instance')
    questestinterop.set('xsi:schemaLocation',
                       'http://www.imsglobal.org/xsd/ims_qtiasiv1p2 http://www.imsglobal.org/xsd/ims_qtiasiv1p2p1.xsd')

    # Assessment
    assessment = ET.SubElement(questestinterop, 'assessment')
    assessment.set('ident', f'quiz_{uuid.uuid4().hex}')
    assessment.set('title', 'Week 10: Neural Networks Quiz')

    # Metadata
    qtimetadata = ET.SubElement(assessment, 'qtimetadata')
    add_metadata(qtimetadata, 'cc_maxattempts', '1')
    add_metadata(qtimetadata, 'qmd_timelimit', '60')
    add_metadata(qtimetadata, 'cc_quiz_type', 'assignment')
    add_metadata(qtimetadata, 'qmd_scoretype', 'percentage')

    # Section
    section = ET.SubElement(assessment, 'section')
    section.set('ident', 'root_section')

    # Add all 30 questions
    questions = get_all_questions()

    for i, q in enumerate(questions, 1):
        add_question(section, i, q)

    return questestinterop

def add_metadata(parent, field, value):
    """Add metadata field"""
    qtimetadatafield = ET.SubElement(parent, 'qtimetadatafield')
    ET.SubElement(qtimetadatafield, 'fieldlabel').text = field
    ET.SubElement(qtimetadatafield, 'fieldentry').text = str(value)

def add_question(section, num, question_data):
    """Add a question to the section"""
    item = ET.SubElement(section, 'item')
    item.set('ident', f'question_{num}')
    item.set('title', f'Question {num}')

    # Metadata
    itemmetadata = ET.SubElement(item, 'itemmetadata')
    qtimetadata = ET.SubElement(itemmetadata, 'qtimetadata')
    add_metadata(qtimetadata, 'question_type', question_data['type'])
    add_metadata(qtimetadata, 'points_possible', str(question_data.get('points', 1)))
    add_metadata(qtimetadata, 'assessment_question_identifierref', f'q_{num}_{uuid.uuid4().hex[:8]}')

    # Presentation
    presentation = ET.SubElement(item, 'presentation')
    material = ET.SubElement(presentation, 'material')
    mattext = ET.SubElement(material, 'mattext')
    mattext.set('texttype', 'text/html')
    mattext.text = f"<p>{question_data['question']}</p>"

    # Response
    if question_data['type'] == 'multiple_choice_question':
        response_lid = ET.SubElement(presentation, 'response_lid')
        response_lid.set('ident', 'response1')
        response_lid.set('rcardinality', 'Single')

        render_choice = ET.SubElement(response_lid, 'render_choice')

        for j, choice in enumerate(question_data['choices']):
            response_label = ET.SubElement(render_choice, 'response_label')
            response_label.set('ident', chr(65 + j))  # A, B, C, D

            material_choice = ET.SubElement(response_label, 'material')
            mattext_choice = ET.SubElement(material_choice, 'mattext')
            mattext_choice.set('texttype', 'text/plain')
            mattext_choice.text = choice

    elif question_data['type'] == 'true_false_question':
        response_lid = ET.SubElement(presentation, 'response_lid')
        response_lid.set('ident', 'response1')
        response_lid.set('rcardinality', 'Single')

        render_choice = ET.SubElement(response_lid, 'render_choice')

        for j, choice in enumerate(['True', 'False']):
            response_label = ET.SubElement(render_choice, 'response_label')
            response_label.set('ident', choice.lower())

            material_choice = ET.SubElement(response_label, 'material')
            mattext_choice = ET.SubElement(material_choice, 'mattext')
            mattext_choice.set('texttype', 'text/plain')
            mattext_choice.text = choice

    # Response processing
    resprocessing = ET.SubElement(item, 'resprocessing')
    outcomes = ET.SubElement(resprocessing, 'outcomes')
    decvar = ET.SubElement(outcomes, 'decvar')
    decvar.set('maxvalue', '100')
    decvar.set('minvalue', '0')
    decvar.set('varname', 'SCORE')
    decvar.set('vartype', 'Decimal')

    # Correct answer
    respcondition = ET.SubElement(resprocessing, 'respcondition')
    respcondition.set('continue', 'No')

    conditionvar = ET.SubElement(respcondition, 'conditionvar')
    varequal = ET.SubElement(conditionvar, 'varequal')
    varequal.set('respident', 'response1')
    varequal.text = question_data['correct']

    setvar = ET.SubElement(respcondition, 'setvar')
    setvar.set('action', 'Set')
    setvar.set('varname', 'SCORE')
    setvar.text = '100'

    # Feedback
    displayfeedback = ET.SubElement(respcondition, 'displayfeedback')
    displayfeedback.set('feedbacktype', 'Response')
    displayfeedback.set('linkrefid', 'correct_fb')

    # Incorrect feedback
    respcondition_incorrect = ET.SubElement(resprocessing, 'respcondition')
    respcondition_incorrect.set('continue', 'Yes')

    conditionvar_incorrect = ET.SubElement(respcondition_incorrect, 'conditionvar')
    ET.SubElement(conditionvar_incorrect, 'other')

    displayfeedback_incorrect = ET.SubElement(respcondition_incorrect, 'displayfeedback')
    displayfeedback_incorrect.set('feedbacktype', 'Response')
    displayfeedback_incorrect.set('linkrefid', 'general_incorrect_fb')

    # Add feedback items
    itemfeedback_correct = ET.SubElement(item, 'itemfeedback')
    itemfeedback_correct.set('ident', 'correct_fb')
    flow_mat = ET.SubElement(itemfeedback_correct, 'flow_mat')
    material_fb = ET.SubElement(flow_mat, 'material')
    mattext_fb = ET.SubElement(material_fb, 'mattext')
    mattext_fb.set('texttype', 'text/html')
    mattext_fb.text = f"<p><strong>Correct!</strong> {question_data['feedback']}</p>"

    itemfeedback_incorrect = ET.SubElement(item, 'itemfeedback')
    itemfeedback_incorrect.set('ident', 'general_incorrect_fb')
    flow_mat_inc = ET.SubElement(itemfeedback_incorrect, 'flow_mat')
    material_fb_inc = ET.SubElement(flow_mat_inc, 'material')
    mattext_fb_inc = ET.SubElement(material_fb_inc, 'mattext')
    mattext_fb_inc.set('texttype', 'text/html')
    mattext_fb_inc.text = f"<p><strong>Incorrect.</strong> {question_data['feedback']}</p>"

def get_all_questions():
    """Return all 30 quiz questions"""
    questions = [
        # Questions 1-5: Basic Concepts
        {
            'type': 'multiple_choice_question',
            'question': 'What is the primary advantage of neural networks over traditional machine learning models?',
            'choices': [
                'They are easier to interpret',
                'They can learn complex non-linear patterns automatically',
                'They require less data',
                'They train faster'
            ],
            'correct': 'B',
            'feedback': 'Neural networks are universal function approximators that can learn complex non-linear decision boundaries without manual feature engineering, unlike traditional ML models.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'Which activation function is most commonly used in hidden layers of modern neural networks?',
            'choices': [
                'Sigmoid',
                'Tanh',
                'ReLU',
                'Softmax'
            ],
            'correct': 'C',
            'feedback': 'ReLU (Rectified Linear Unit) is the most common activation for hidden layers because it is computationally efficient, reduces the vanishing gradient problem, and introduces sparsity.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'In the context of neural networks, what is an "epoch"?',
            'choices': [
                'One weight update step',
                'One complete pass through the entire training dataset',
                'One forward propagation',
                'One batch of data'
            ],
            'correct': 'B',
            'feedback': 'An epoch is one complete pass through the entire training dataset. Multiple iterations (weight updates) occur within each epoch.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'If you have 1000 training samples and a batch size of 50, how many iterations equal one epoch?',
            'choices': [
                '10',
                '20',
                '50',
                '1000'
            ],
            'correct': 'B',
            'feedback': 'Iterations per epoch = Total samples / Batch size = 1000 / 50 = 20 iterations. Each iteration processes one batch and updates the weights once.'
        },
        {
            'type': 'true_false_question',
            'question': 'Feature scaling is optional for neural networks and does not significantly impact training.',
            'correct': 'false',
            'feedback': 'FALSE. Feature scaling is CRITICAL for neural networks. Without it, features with larger scales dominate the loss function and gradient calculations, leading to slow or failed convergence.'
        },

        # Questions 6-10: Architecture
        {
            'type': 'multiple_choice_question',
            'question': 'In MLPClassifier, what does hidden_layer_sizes=(100, 50) specify?',
            'choices': [
                'One hidden layer with 150 neurons',
                'Two hidden layers with 100 and 50 neurons respectively',
                'A total of 100 neurons split into 50 layers',
                'A maximum of 100 neurons and minimum of 50'
            ],
            'correct': 'B',
            'feedback': 'The tuple (100, 50) specifies two hidden layers: the first with 100 neurons and the second with 50 neurons. The network architecture is: Input → 100 neurons → 50 neurons → Output.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'Which output layer activation function does MLPClassifier use for binary classification?',
            'choices': [
                'ReLU',
                'Sigmoid (logistic)',
                'Softmax',
                'Tanh'
            ],
            'correct': 'B',
            'feedback': 'For binary classification, MLPClassifier automatically uses sigmoid (logistic) activation on 1 output neuron, producing a probability between 0 and 1.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'For a multi-class classification problem with 5 classes, how many output neurons does MLPClassifier create?',
            'choices': [
                '1',
                '2',
                '4',
                '5'
            ],
            'correct': 'D',
            'feedback': 'MLPClassifier creates one output neuron per class (5 neurons for 5 classes) and uses softmax activation to produce probabilities that sum to 1.0.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What is the mathematical formula for the ReLU activation function?',
            'choices': [
                'f(x) = 1 / (1 + e^-x)',
                'f(x) = max(0, x)',
                'f(x) = tanh(x)',
                'f(x) = x^2'
            ],
            'correct': 'B',
            'feedback': 'ReLU is defined as f(x) = max(0, x), which outputs x if x > 0, otherwise 0. This introduces non-linearity while being computationally efficient.'
        },
        {
            'type': 'true_false_question',
            'question': 'Using only linear activation functions in a multi-layer neural network would allow it to learn complex non-linear patterns.',
            'correct': 'false',
            'feedback': 'FALSE. Stacking linear functions produces another linear function, so the network can only learn linear decision boundaries. Non-linear activations (ReLU, sigmoid, tanh) are essential for learning complex patterns.'
        },

        # Questions 11-15: Training Process
        {
            'type': 'multiple_choice_question',
            'question': 'What is backpropagation?',
            'choices': [
                'The process of feeding data forward through the network',
                'The algorithm for computing gradients and updating weights using the chain rule',
                'The method for selecting the best architecture',
                'The technique for scaling features'
            ],
            'correct': 'B',
            'feedback': 'Backpropagation is the algorithm that computes gradients of the loss function with respect to weights using the chain rule, enabling the network to learn by updating weights in the direction that reduces loss.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'Which solver (optimizer) is the default and generally recommended for MLPClassifier?',
            'choices': [
                'sgd (Stochastic Gradient Descent)',
                'lbfgs',
                'adam (Adaptive Moment Estimation)',
                'newton-cg'
            ],
            'correct': 'C',
            'feedback': 'Adam (Adaptive Moment Estimation) is the default and recommended solver because it uses adaptive learning rates, converges faster, and is more robust to hyperparameter choices than SGD.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What does the max_iter parameter control in MLPClassifier?',
            'choices': [
                'Maximum number of batches per epoch',
                'Maximum number of epochs (complete passes through training data)',
                'Maximum number of hidden layers',
                'Maximum number of neurons'
            ],
            'correct': 'B',
            'feedback': 'max_iter specifies the maximum number of epochs - complete passes through the entire training dataset. Default is 200, but may need to be increased for convergence.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What is the purpose of the learning rate in neural network training?',
            'choices': [
                'To determine how many epochs to train',
                'To control the step size when updating weights during gradient descent',
                'To specify the number of hidden layers',
                'To set the batch size'
            ],
            'correct': 'B',
            'feedback': 'The learning rate controls the step size when updating weights: weights = weights - learning_rate * gradient. Too high causes oscillation, too low causes slow convergence.'
        },
        {
            'type': 'true_false_question',
            'question': 'A larger batch size always leads to better model performance.',
            'correct': 'false',
            'feedback': 'FALSE. Batch size involves trade-offs: larger batches provide more stable gradients and faster computation but may lead to poorer generalization. Mini-batches (32-256) typically offer the best balance.'
        },

        # Questions 16-20: Regularization & Overfitting
        {
            'type': 'multiple_choice_question',
            'question': 'What is the purpose of the alpha parameter in MLPClassifier?',
            'choices': [
                'Controls the learning rate',
                'Sets the number of epochs',
                'Controls L2 regularization strength to prevent overfitting',
                'Determines the activation function'
            ],
            'correct': 'C',
            'feedback': 'Alpha controls L2 regularization strength. Higher alpha penalizes large weights more, creating simpler models and reducing overfitting. Default is 0.0001.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'You observe training accuracy of 95% but test accuracy of 70%. What is the problem?',
            'choices': [
                'Underfitting',
                'Overfitting',
                'Perfect fit',
                'Data leakage'
            ],
            'correct': 'B',
            'feedback': 'This large gap between training (95%) and test accuracy (70%) indicates overfitting - the model has memorized the training data rather than learning generalizable patterns.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'Which of the following is NOT a valid strategy to reduce overfitting in neural networks?',
            'choices': [
                'Increase alpha (L2 regularization)',
                'Enable early stopping',
                'Increase the number of neurons and layers',
                'Get more training data'
            ],
            'correct': 'C',
            'feedback': 'Increasing neurons and layers increases model capacity and WORSENS overfitting. To reduce overfitting: increase regularization, enable early stopping, simplify architecture, or get more data.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What does early_stopping=True do in MLPClassifier?',
            'choices': [
                'Stops after reaching max_iter',
                'Stops training when validation performance stops improving',
                'Stops when training accuracy reaches 100%',
                'Stops when learning rate becomes too small'
            ],
            'correct': 'B',
            'feedback': 'early_stopping=True monitors validation set performance and stops training if it doesn\'t improve for n_iter_no_change epochs (default 10), preventing overfitting.'
        },
        {
            'type': 'true_false_question',
            'question': 'When early_stopping=True, MLPClassifier automatically creates a validation set from the training data.',
            'correct': 'true',
            'feedback': 'TRUE. With early_stopping=True, MLPClassifier uses validation_fraction (default 0.1 = 10%) of the training data for validation, creating a three-way split: training subset, validation subset, and your test set.'
        },

        # Questions 21-25: Data Preprocessing & Pipelines
        {
            'type': 'multiple_choice_question',
            'question': 'What is data leakage in the context of feature scaling?',
            'choices': [
                'When the scaler uses information from the test set during training',
                'When data is lost during transformation',
                'When features have missing values',
                'When the model is too complex'
            ],
            'correct': 'A',
            'feedback': 'Data leakage occurs when the scaler is fit on the entire dataset (including test data) before splitting. The scaler learns statistics from test data that the model shouldn\'t have access to, leading to overly optimistic results.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What is the correct order for preprocessing and training?',
            'choices': [
                'Scale → Split → Train',
                'Split → Scale (fit on train) → Train',
                'Train → Scale → Split',
                'Scale → Train → Split'
            ],
            'correct': 'B',
            'feedback': 'Correct order: 1) Split data first, 2) Fit scaler ONLY on training data, 3) Transform both train and test, 4) Train model. This prevents data leakage.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'In a scikit-learn Pipeline, how do you specify a parameter for a specific step in GridSearchCV?',
            'choices': [
                'Use the parameter name directly',
                'Use step_name__parameter_name (double underscore)',
                'Use step_name.parameter_name (dot notation)',
                'Use step_name-parameter_name (hyphen)'
            ],
            'correct': 'B',
            'feedback': 'Use double underscore notation: step_name__parameter_name. Example: "mlp__alpha" to tune the alpha parameter of the mlp step in the pipeline.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What is the main benefit of using Pipelines in scikit-learn?',
            'choices': [
                'Makes models train faster',
                'Automatically prevents data leakage by handling fit/transform correctly',
                'Reduces the amount of data needed',
                'Eliminates the need for cross-validation'
            ],
            'correct': 'B',
            'feedback': 'Pipelines ensure preprocessing steps (like scaling) are fit only on training data and prevent data leakage. They also make code cleaner and enable deploying the entire workflow as a single object.'
        },
        {
            'type': 'true_false_question',
            'question': 'When using StandardScaler with test data, you should call fit_transform() on the test set.',
            'correct': 'false',
            'feedback': 'FALSE. Only call transform() on test data, never fit_transform(). The scaler should be fit only on training data, then used to transform test data using those learned parameters.'
        },

        # Questions 26-30: Advanced Topics
        {
            'type': 'multiple_choice_question',
            'question': 'Which scenario is BEST suited for using neural networks?',
            'choices': [
                'Small dataset (100 samples) with simple linear relationships',
                'Large dataset (10,000+ samples) with complex non-linear patterns',
                'Need for maximum interpretability of model decisions',
                'Limited computational resources'
            ],
            'correct': 'B',
            'feedback': 'Neural networks excel with large datasets and complex non-linear patterns. They struggle with small datasets, aren\'t interpretable, and require significant computation.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'What does the loss_curve_ attribute of a trained MLPClassifier contain?',
            'choices': [
                'Predictions for training data',
                'Loss value at each epoch during training',
                'Confusion matrix',
                'Feature importances'
            ],
            'correct': 'B',
            'feedback': 'loss_curve_ stores the loss value at each training iteration/epoch, allowing you to visualize the learning process and diagnose training issues like slow convergence or oscillation.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'If you observe that the loss_curve_ is flat (not decreasing), what is the most likely cause?',
            'choices': [
                'Learning rate is too high',
                'Learning rate is too low',
                'Model is overfitting',
                'Batch size is too small'
            ],
            'correct': 'B',
            'feedback': 'A flat loss curve indicates the learning rate is too low - weight updates are too small to make progress. Increase learning_rate_init or use learning_rate="adaptive".'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'For a regression problem, which class should you use instead of MLPClassifier?',
            'choices': [
                'MLPRegressor',
                'LinearRegression',
                'LogisticRegression',
                'MLPPredictor'
            ],
            'correct': 'A',
            'feedback': 'MLPRegressor is the neural network class for regression tasks (predicting continuous values). It uses MSE loss and has no activation function on the output layer.'
        },
        {
            'type': 'multiple_choice_question',
            'question': 'You need to build a model for a high-stakes medical diagnosis where interpretability is crucial. Should you use a neural network?',
            'choices': [
                'Yes, because neural networks are the most accurate',
                'No, consider decision trees or logistic regression for interpretability',
                'Yes, if you have enough data',
                'No, neural networks cannot work with medical data'
            ],
            'correct': 'B',
            'feedback': 'For high-stakes decisions requiring interpretability, simpler models like decision trees or logistic regression are better. Neural networks are "black boxes" that are difficult to explain to stakeholders, doctors, or patients.'
        }
    ]

    return questions

def prettify_xml(elem):
    """Return a pretty-printed XML string"""
    rough_string = ET.tostring(elem, encoding='utf-8')
    reparsed = minidom.parseString(rough_string)
    return reparsed.toprettyxml(indent="  ", encoding='utf-8').decode('utf-8')

def create_manifest():
    """Create imsmanifest.xml for Canvas QTI package"""
    manifest = ET.Element('manifest')
    manifest.set('identifier', f'manifest_{uuid.uuid4().hex}')
    manifest.set('xmlns', 'http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1')
    manifest.set('xmlns:lom', 'http://ltsc.ieee.org/xsd/imsccv1p1/LOM/resource')
    manifest.set('xmlns:imsmd', 'http://www.imsglobal.org/xsd/imsmd_v1p2')
    manifest.set('xmlns:xsi', 'http://www.w3.org/2001/XMLSchema-instance')
    manifest.set('xsi:schemaLocation',
                'http://www.imsglobal.org/xsd/imsccv1p1/imscp_v1p1 http://www.imsglobal.org/xsd/imscp_v1p1.xsd')

    metadata = ET.SubElement(manifest, 'metadata')
    schema = ET.SubElement(metadata, 'schema')
    schema.text = 'IMS Common Cartridge'
    schemaversion = ET.SubElement(metadata, 'schemaversion')
    schemaversion.text = '1.1.0'

    organizations = ET.SubElement(manifest, 'organizations')

    resources = ET.SubElement(manifest, 'resources')
    resource = ET.SubElement(resources, 'resource')
    resource.set('identifier', f'resource_{uuid.uuid4().hex}')
    resource.set('type', 'imsqti_xmlv1p2/imscc_xmlv1p1/assessment')
    resource.set('href', 'week10_neural_networks_quiz.xml')

    file_elem = ET.SubElement(resource, 'file')
    file_elem.set('href', 'week10_neural_networks_quiz.xml')

    return prettify_xml(manifest)

def main():
    """Generate quiz and create ZIP file"""
    print("Generating Week 10 Neural Networks Quiz...")

    # Create quiz XML
    quiz_xml = create_qti_quiz()
    quiz_string = prettify_xml(quiz_xml)

    # Write quiz XML file
    with open('week10_neural_networks_quiz.xml', 'w', encoding='utf-8') as f:
        f.write(quiz_string)

    print("✓ Quiz XML created: week10_neural_networks_quiz.xml")

    # Create manifest
    manifest_string = create_manifest()
    with open('imsmanifest.xml', 'w', encoding='utf-8') as f:
        f.write(manifest_string)

    print("✓ Manifest created: imsmanifest.xml")

    # Create ZIP file
    zip_filename = 'week10-neural-networks-quiz.zip'
    with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
        zipf.write('week10_neural_networks_quiz.xml')
        zipf.write('imsmanifest.xml')

    print(f"✓ Canvas QTI package created: {zip_filename}")

    # Cleanup temporary files
    os.remove('week10_neural_networks_quiz.xml')
    os.remove('imsmanifest.xml')

    print("\n" + "="*60)
    print("SUCCESS! Quiz package ready for Canvas import")
    print("="*60)
    print(f"\nFile: {zip_filename}")
    print("Questions: 30")
    print("Question Types: Multiple Choice (25), True/False (5)")
    print("Features: Detailed feedback on all answers")
    print("\nTo import:")
    print("1. Go to Canvas course")
    print("2. Navigate to Quizzes")
    print("3. Click 'Import Quiz'")
    print("4. Select 'QTI .zip file'")
    print(f"5. Upload {zip_filename}")
    print("="*60)

if __name__ == '__main__':
    main()
