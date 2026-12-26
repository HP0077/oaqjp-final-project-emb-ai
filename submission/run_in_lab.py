# Run this inside the IBM Skills Network lab (Watson only works there):
#   cd oaqjp-final-project-emb-ai
#   python3 submission/run_in_lab.py
# It creates 2b, 3b, 4b, 5b and 8b in the submission folder.
import os
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'submission')
sys.path.insert(0, ROOT)
os.chdir(ROOT)


def shell(filename, lines):
    # runs each line like the python3 shell would and saves what it shows
    text = ''
    env = {}
    for line in lines:
        text += '>>> ' + line + '\n'
        try:
            result = eval(line, env)
            if result is not None:
                text += repr(result) + '\n'
        except SyntaxError:
            exec(line, env)
    save(filename, text)


def command(filename, cmd):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    save(filename, '$ ' + cmd + '\n' + result.stdout + result.stderr)


def save(filename, text):
    with open(os.path.join(OUT, filename), 'w') as f:
        f.write(text)
    print('----- ' + filename + ' -----')
    print(text)


shell('2b_application_creation', [
    'from EmotionDetection.emotion_detection import emotion_detector',
    'emotion_detector("I love this new technology.")',
])
shell('3b_formatted_output_test', [
    'from EmotionDetection.emotion_detection import emotion_detector',
    'emotion_detector("I am so happy I am doing this")',
])
shell('4b_packaging_test', [
    'from EmotionDetection.emotion_detection import emotion_detector',
    'emotion_detector("I hate working long hours")',
])
command('5b_unit_testing_result', 'python3 test_emotion_detection.py')
command('8b_static_code_analysis', 'pylint server.py')
