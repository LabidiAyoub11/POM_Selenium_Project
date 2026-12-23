pipeline {
    agent any

    environment {
        PYTHON = 'C:\\Users\\aylabidi\\AppData\\Local\\Programs\\Python\\Python313\\python.exe'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python') {
            steps {
                bat '''
                    "%PYTHON%" -m venv .venv
                    .venv\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '''
                    if not exist reports mkdir reports
                    .venv\\Scripts\\python.exe -m pytest -v --junitxml=reports/results.xml
                '''
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'reports/results.xml'
        }
    }
}