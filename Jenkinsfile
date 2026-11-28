
pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
                echo 'EventNest source code checked out successfully.'
            }
        }

        stage('Install Dependencies') {
            steps {
                bat '''
                    python -m venv venv
                    venv\\Scripts\\python.exe -m pip install --upgrade pip
                    venv\\Scripts\\python.exe -m pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                bat '''
                    venv\\Scripts\\python.exe -m pytest -v --junitxml=test-results.xml
                '''
            }
            post {
                always {
                    junit testResults: 'test-results.xml', allowEmptyResults: true
                }
            }
        }

        stage('Docker Build') {
            steps {
                bat '''
                    docker build -t eventnest:%BUILD_NUMBER% -t eventnest:latest .
                '''
            }
        }
    }

    post {
        success {
            echo 'SUCCESS: EventNest pipeline completed!'
        }

        failure {
            echo 'FAILED: Please check the Jenkins console output.'
        }
    }
}
