from flask import Flask, render_template
app=Flask(__name__)
@app.route('/')
def home():
    projects= [ {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image': 'images/number-guessing-game.jpg'},

         {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/Password-Generator.jpg'},

        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/youtube.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/file.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/sale.jpg'},
         {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/calculator.jpg'},
         {
         'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/voice.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/images.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/face.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/volume.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/articles.jpg'},
         {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/colour.jpg'},
         {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
         'image':'images/translation.jpg'},   
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/weather.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/sales.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/texttospeech.jpg'},
        {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/titanic.jpg'},
               {
         'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/webscraping.jpg'},
                       {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/wordfrequency.jpg'},
                               {
        'title': '  ',
        'description': '',
        'tech_stack': ['بايثون'],
        'github_url': '',
        'image':'images/speechrecognition.jpg'},
    
    ]
    return render_template('index.html', projects= projects)
if __name__=='__main__':
    app.run(debug=True)