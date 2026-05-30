pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                git branch:'main', url:'https://github.com/Kathirvel-I21/Django.git'
            }
        }

        stage('Build') {
            steps {
                echo'Building Project..'
            }
        }

        stage('Test') {
            steps {
                echo'Testing Application...'
            }
        }
    }
}