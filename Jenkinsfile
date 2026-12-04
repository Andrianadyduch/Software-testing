pipeline {
    agent any

    options {
        skipDefaultCheckout(true)
    }

    triggers {
        pollSCM('H/5 * * * *')
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Lint') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install pylint behave selenium
                    .venv/bin/pylint --disable=C,R \
                        features/steps/ pages/
                '''
            }
        }

        stage('Install') {
            steps {
                sh '.venv/bin/pip install -r requirements.txt'
            }
        }

        stage('Test') {
            steps {
                catchError(buildResult: 'UNSTABLE', stageResult: 'FAILURE') {
                    sh '''
                        rm -rf allure-results
                        .venv/bin/behave \
                            -f allure_behave.formatter:AllureFormatter \
                            -o allure-results
                    '''
                }
            }
        }
    }

    post {
        always {
            allure includeProperties: false,
                   jdk: '',
                   results: [[path: 'allure-results']]
        }

        failure {
            echo 'Pipeline failed.'
        }
    }
}
