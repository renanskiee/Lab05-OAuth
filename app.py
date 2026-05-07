from flask import Flask, redirect, url_for, session, jsonify
from authlib.integrations.flask_client import OAuth

app = Flask(__name__)
app.secret_key = "my_super_secret_key_12345"

oauth = OAuth(app)

github = oauth.register(
    name='github',
    client_id='Ov23liEMgVg1iui7zX6o',
    client_secret='5d78dd6d3d2fd5feb88fe9c7d8373948dba07446',
    access_token_url='https://github.com/login/oauth/access_token',
    authorize_url='https://github.com/login/oauth/authorize',
    api_base_url='https://api.github.com/',
    client_kwargs={'scope': 'user:email'},
)

@app.route('/')
def home():
    return '<a href="/login">Login with GitHub</a>'

@app.route('/login')
def login():
    redirect_uri = url_for('callback', _external=True)
    return github.authorize_redirect(redirect_uri)

@app.route('/callback')
def callback():
    token = github.authorize_access_token()
    user = github.get('user').json()

    session['user'] = user

    return redirect('/profile')

@app.route('/profile')
def profile():

    if 'user' not in session:
        return "Unauthorized", 401

    return jsonify(session['user'])

@app.route('/logout')
def logout():
    session.pop('user', None)

    return "Logged out successfully"

# BONUS ROUTE
@app.route('/api/secure-data')
def secure_data():

    if 'user' not in session:
        return "Unauthorized", 401

    return jsonify({
        "message": "This is protected secure data"
    })

if __name__ == '__main__':
    app.run(debug=True)