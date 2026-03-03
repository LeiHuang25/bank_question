import nltk
import os
import time
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from wordcloud import WordCloud
import matplotlib.pyplot as plt
from fuzzywuzzy import fuzz

folder_path = "answers"
last_modified_time = 0

# Initialiser un dictionnaire pour stocker toutes les réponses
answers_dict = {}

stop_words = set(stopwords.words('english'))
lemmatizer = WordNetLemmatizer()

def add_answer(answer):
    global answers_dict4
    matched_key = None
    for key, value in answers_dict.items():
        if fuzz.ratio(answer, key) > 80:
            matched_key = key
            value.append(answer)
            break
    if matched_key is None:
        answers_dict[answer] = [answer]

def generate_wordcloud():
    global last_modified_time
    global answers_dict
    all_answers = ""
    for filename in os.listdir(folder_path):
        if filename.endswith(".txt"):
            file_path = os.path.join(folder_path, filename)
            modified_time = os.path.getmtime(file_path)
            if modified_time > last_modified_time:
                last_modified_time = modified_time
                with open(file_path, "r") as f:
                    all_answers += f.read()

    if not all_answers:
        return

    # clear the answers dictionary
    answers_dict.clear()

    # tokenize text and lemmatize words
    words = nltk.word_tokenize(all_answers.lower())
    lemmatized_words = [lemmatizer.lemmatize(word) for word in words if word.isalpha()]
    filtered_words = [word for word in lemmatized_words if word not in stop_words]

    # add answers to the dictionary
    for word in filtered_words:
        add_answer(word)

    print(answers_dict)
    text = ""
    for key, value in answers_dict.items():
        text += key + " "
    wordcloud = WordCloud(width=800, height=800, background_color='white', min_font_size=10).generate(text)

    # plot the word cloud
    plt.clf()
    plt.imshow(wordcloud)
    plt.axis("off")
    plt.tight_layout(pad=0)
    plt.draw()
    plt.pause(1)
    # Supprimer les anciennes images
    if os.path.exists('wordcloud.png'):
        os.remove('wordcloud.png')

# Enregistrer la nouvelle image
    wordcloud.to_file('wordcloud.png')



plt.ion()
while True:
    generate_wordcloud()
