"""
Email Spam Detection Dataset Generator
Week 7 Assignment - Support Vector Machines

This script generates a synthetic email dataset with features extracted
from email characteristics. The goal is to classify emails as spam or legitimate.

Features are designed to reflect real email spam detection patterns.
"""

import numpy as np
import pandas as pd
from sklearn.datasets import make_classification


def generate_spam_dataset(n_samples=800, noise=0.15):
    """
    Generate synthetic email spam dataset with realistic features.

    Parameters:
    -----------
    n_samples : int
        Total number of emails to generate
    noise : float
        Amount of noise/randomness in the data

    Returns:
    --------
    pandas.DataFrame
        Dataset with email features and spam labels
    """

    # Generate base classification data
    # We'll have more legitimate emails than spam (60% legitimate, 40% spam)
    n_legitimate = int(n_samples * 0.6)
    n_spam = n_samples - n_legitimate

    # ===== SPAM EMAILS (Class 1) =====
    # Spam emails tend to have these characteristics:

    # 1. Many capital letters (shouting)
    spam_capital_ratio = np.random.beta(5, 2, n_spam) * 100  # Higher capital letter ratio

    # 2. Many exclamation marks
    spam_exclamation_count = np.random.poisson(8, n_spam)  # More exclamations

    # 3. Many dollar signs
    spam_dollar_count = np.random.poisson(4, n_spam)

    # 4. Longer subject lines (trying to grab attention)
    spam_subject_length = np.random.normal(45, 12, n_spam).clip(10, 100)

    # 5. More suspicious links
    spam_link_count = np.random.poisson(6, n_spam)

    # 6. Many "urgent" words (free, win, urgent, act now, etc.)
    spam_urgent_words = np.random.poisson(7, n_spam)

    # 7. Fewer legitimate words
    spam_legit_words = np.random.poisson(3, n_spam)

    # 8. More HTML content (fancy formatting)
    spam_html_ratio = np.random.beta(6, 2, n_spam) * 100

    # 9. More images
    spam_image_count = np.random.poisson(3, n_spam)

    # 10. Longer emails (to get past filters)
    spam_email_length = np.random.normal(1500, 500, n_spam).clip(200, 5000)

    # ===== LEGITIMATE EMAILS (Class 0) =====
    # Legitimate emails have different characteristics:

    # 1. Fewer capital letters
    legit_capital_ratio = np.random.beta(2, 5, n_legitimate) * 100

    # 2. Few exclamation marks
    legit_exclamation_count = np.random.poisson(1, n_legitimate)

    # 3. Few or no dollar signs
    legit_dollar_count = np.random.poisson(0.5, n_legitimate)

    # 4. Moderate subject length
    legit_subject_length = np.random.normal(30, 10, n_legitimate).clip(10, 80)

    # 5. Fewer links
    legit_link_count = np.random.poisson(2, n_legitimate)

    # 6. Fewer "urgent" words
    legit_urgent_words = np.random.poisson(1, n_legitimate)

    # 7. More legitimate business words
    legit_legit_words = np.random.poisson(8, n_legitimate)

    # 8. Less HTML (more plain text)
    legit_html_ratio = np.random.beta(2, 5, n_legitimate) * 100

    # 9. Fewer images
    legit_image_count = np.random.poisson(0.5, n_legitimate)

    # 10. Shorter, more concise emails
    legit_email_length = np.random.normal(800, 400, n_legitimate).clip(100, 3000)

    # Combine features
    capital_ratio = np.concatenate([legit_capital_ratio, spam_capital_ratio])
    exclamation_count = np.concatenate([legit_exclamation_count, spam_exclamation_count])
    dollar_count = np.concatenate([legit_dollar_count, spam_dollar_count])
    subject_length = np.concatenate([legit_subject_length, spam_subject_length])
    link_count = np.concatenate([legit_link_count, spam_link_count])
    urgent_words = np.concatenate([legit_urgent_words, spam_urgent_words])
    legit_words = np.concatenate([legit_legit_words, spam_legit_words])
    html_ratio = np.concatenate([legit_html_ratio, spam_html_ratio])
    image_count = np.concatenate([legit_image_count, spam_image_count])
    email_length = np.concatenate([legit_email_length, spam_email_length])

    # Labels (0 = legitimate, 1 = spam)
    labels = np.concatenate([np.zeros(n_legitimate), np.ones(n_spam)])

    # Add some noise to make it more realistic (flip some labels)
    n_flip = int(n_samples * noise)
    flip_indices = np.random.choice(n_samples, n_flip, replace=False)

    # Create DataFrame
    df = pd.DataFrame({
        'capital_letter_ratio': capital_ratio,
        'exclamation_count': exclamation_count,
        'dollar_sign_count': dollar_count,
        'subject_length': subject_length,
        'link_count': link_count,
        'urgent_word_count': urgent_words,
        'business_word_count': legit_words,
        'html_content_ratio': html_ratio,
        'image_count': image_count,
        'email_length': email_length,
        'is_spam': labels.astype(int)
    })

    # Apply noise by flipping labels
    df.loc[flip_indices, 'is_spam'] = 1 - df.loc[flip_indices, 'is_spam']

    # Shuffle the dataset
    df = df.sample(frac=1, random_state=42).reset_index(drop=True)

    # Add some derived features that students might find useful
    df['caps_exclaim_ratio'] = df['capital_letter_ratio'] / (df['exclamation_count'] + 1)
    df['links_per_100_chars'] = (df['link_count'] / df['email_length']) * 100

    return df


def generate_summary_statistics(df):
    """Generate and print summary statistics for the dataset."""
    print("\n" + "="*70)
    print("EMAIL SPAM DETECTION DATASET - SUMMARY")
    print("="*70)

    print(f"\nTotal emails: {len(df)}")
    print(f"  Legitimate: {(df['is_spam'] == 0).sum()} ({(df['is_spam'] == 0).sum()/len(df)*100:.1f}%)")
    print(f"  Spam:       {(df['is_spam'] == 1).sum()} ({(df['is_spam'] == 1).sum()/len(df)*100:.1f}%)")

    print("\nFeature Statistics by Class:")
    print("-"*70)

    features_to_show = [
        'capital_letter_ratio',
        'exclamation_count',
        'dollar_sign_count',
        'urgent_word_count',
        'link_count'
    ]

    for feature in features_to_show:
        legit_mean = df[df['is_spam'] == 0][feature].mean()
        spam_mean = df[df['is_spam'] == 1][feature].mean()
        print(f"\n{feature}:")
        print(f"  Legitimate emails: {legit_mean:.2f}")
        print(f"  Spam emails:       {spam_mean:.2f}")
        print(f"  Difference:        {spam_mean - legit_mean:+.2f}")

    print("\n" + "="*70)
    print("Dataset generated successfully!")
    print("="*70 + "\n")


if __name__ == "__main__":
    # Generate the dataset
    print("Generating email spam detection dataset...")
    df = generate_spam_dataset(n_samples=800, noise=0.15)

    # Save to CSV
    output_file = 'email_spam_data.csv'
    df.to_csv(output_file, index=False)
    print(f"✓ Dataset saved to: {output_file}")

    # Display summary statistics
    generate_summary_statistics(df)

    # Show first few rows
    print("First 5 rows of the dataset:")
    print(df.head())

    print("\n\nFeature Descriptions:")
    print("-"*70)
    print("capital_letter_ratio:  % of characters that are uppercase")
    print("exclamation_count:     Number of exclamation marks (!)")
    print("dollar_sign_count:     Number of dollar signs ($)")
    print("subject_length:        Length of email subject line")
    print("link_count:           Number of hyperlinks in email")
    print("urgent_word_count:    Count of urgent words (FREE, WIN, ACT NOW, etc.)")
    print("business_word_count:  Count of legitimate business terms")
    print("html_content_ratio:   % of email that is HTML formatting")
    print("image_count:          Number of images embedded")
    print("email_length:         Total length of email in characters")
    print("caps_exclaim_ratio:   Derived feature: capitals / exclamations")
    print("links_per_100_chars:  Derived feature: link density")
    print("is_spam:              Target variable (0=legitimate, 1=spam)")
