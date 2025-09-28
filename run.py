from app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)

#create database finedu_db
#use database finedu_db