from website import create_app #this allows to import functions (create_app) which runs the code in the __init__.py file in the website folder

app = create_app()

if __name__=='__main__': #only if we actually Run this file (not just import it)..
    app.run(debug=True) #... then execute this file. (to avoid running it if importing elsewhere?)
