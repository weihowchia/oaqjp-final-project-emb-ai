# Final project

A Flask web app that uses IBM Watson NLP to score anger, disgust, fear, joy, and sadness in a statement and report the emotion with the highest score.

## Install dependencies

From the `final_project` directory in the IBM Skills Network lab, run:

```bash
python3 -m pip install Flask requests pylint
```

Use the same Python interpreter to install the dependencies and run the commands below. In Windows PowerShell, use `python` if that is your Python 3 command.

## Run the app

```bash
python3 server.py
```

For a local run, open [http://localhost:5000/](http://localhost:5000/). In the IBM Skills Network lab, open **Launch Application** in the Skills Network Toolbox, enter port `5000`, and click **Your Application**. [Cloud IDE instructions](https://docs.labs.skills.network/troubleshooting/#i-cant-open-my-application-in-the-browser-in-cloud-ide)

Enter a statement and click **Run Sentiment Analysis**. Blank input displays **Invalid text! Please try again!**.

## Run tests and static analysis

```bash
python3 -m unittest -v test_emotion_detection
python3 -m pylint server.py
```

The tests check the dominant emotion for five statements. The tests and the app's predictions require a connection to the Watson Emotion Predict endpoint. Run them in the IBM Skills Network lab if the endpoint times out from your computer.
