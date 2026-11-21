pipeline {
    agent any

    environment {
        DOCKER_USER = 'your-dockerhub-username'     // change this
        IMAGE       = "${DOCKER_USER}/eventnest"
        TAG         = "${env.BUILD_NUMBER}"
    }

    options {
        timestamps()
        disableConcurrentBuilds()
    }

    stages {
        stage('Checkout') {
            steps { checkout scm }
        }

        stage('Install') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --quiet -r requirements.txt
                '''
            }
        }

        stage('Test') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -q --junitxml=test-results.xml
                '''
            }
            post {
                always { junit 'test-results.xml' }
            }
        }

        stage('Docker Build') {
            steps {
                sh "docker build -t ${IMAGE}:${TAG} -t ${IMAGE}:latest ."
            }
        }

        stage('Push Image') {
            when { expression { env.BRANCH_NAME == 'main' || (env.GIT_BRANCH ?: '').endsWith('main') } }
            steps {
                withCredentials([usernamePassword(credentialsId: 'dockerhub-creds',
                                                  usernameVariable: 'U', passwordVariable: 'P')]) {
                    sh '''
                        echo "$P" | docker login -u "$U" --password-stdin
                        docker push ${IMAGE}:${TAG}
                        docker push ${IMAGE}:latest
                    '''
                }
            }
        }

        stage('Deploy to Kubernetes') {
            when { expression { env.BRANCH_NAME == 'main' || (env.GIT_BRANCH ?: '').endsWith('main') } }
            steps {
                withCredentials([file(credentialsId: 'kubeconfig', variable: 'KUBECONFIG')]) {
                    sh '''
                        sed "s|DOCKER_USER/eventnest:IMAGE_TAG|${IMAGE}:${TAG}|" k8s/deployment.yaml > k8s/rendered.yaml
                        kubectl apply -f k8s/rendered.yaml
                        kubectl rollout status deployment/eventnest --timeout=120s
                    '''
                }
            }
        }
    }

    post {
        success { echo "EventNest build ${TAG} passed." }
        failure { echo "Build ${TAG} failed - check the stage logs above." }
        always  { sh 'docker logout || true' }
    }
}
