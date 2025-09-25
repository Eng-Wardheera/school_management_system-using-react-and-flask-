from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from flask_login import current_user
import numpy as np
from datetime import datetime, timedelta
from app import db

 
# Intermediate table for likes (Many-to-Many)
blog_likes = db.Table(
    'blog_likes',
    db.Column('user_id', db.Integer, db.ForeignKey('users.id'), primary_key=True),
    db.Column('blog_id', db.Integer, db.ForeignKey('blog_posts.id'), primary_key=True),
    db.Column('created_at', db.DateTime, default=datetime.utcnow)  # optional
)

# -------------------------------
#----------- 1. Role Model ------
# -------------------------------
class Role(db.Model):
    __tablename__ = 'roles'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)
    description = db.Column(db.String(255))

    # Relationship to User
    users = db.relationship('User', back_populates='role_id_fk')


    def __repr__(self):
        return f"<Role {self.name}>"

# -------------------------------
# ------ 2. User Model ----------
# -------------------------------
class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(150), unique=True)
    email = db.Column(db.String(150), unique=True)
    fullname = db.Column(db.String(150), unique=True)
    password = db.Column(db.String(150))
    phone = db.Column(db.String(20))
    country = db.Column(db.String(255))
    city = db.Column(db.String(255))
    state = db.Column(db.String(255))
    address = db.Column(db.String(255))
    bio = db.Column(db.Text)  # Add bio field
    role = db.Column(db.String(50))
     # Add this:
    # ✅ Add ForeignKey with a custom name
    role_id = db.Column(
        db.Integer,
        db.ForeignKey('roles.id', name='fk_user_role')  # ← HERE
    )

    # Relationship to role
    role_id_fk = db.relationship('Role', back_populates='users')


    photo = db.Column(db.String(255))
    status = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    last_active = db.Column(db.DateTime, default=datetime.utcnow)
    is_verified = db.Column(db.Boolean, default=False)  # Add this line for verification
    photo_visibility = db.Column(db.String(20), default='everyone')  # 'everyone' or 'only_me'
    auth_status = db.Column(db.String(10), nullable=False, default='logout')  # 'login' or 'logout'
    session_token = db.Column(db.String(64), nullable=True)  # <-- column cusub
    login_time = db.Column(db.DateTime, nullable=True, default=None)
    last_seen = db.Column(db.DateTime, default=datetime.utcnow)

 
   # Foreign key to TeamMembership
    team_membership_id = db.Column(db.Integer, db.ForeignKey('team_membership.id'))

    # Add this column:
    auth_provider = db.Column(db.String(50), default='local')  # or nullable=True if you want

    # Optional Socials
    facebook = db.Column(db.String(255), default=None)
    twitter = db.Column(db.String(255), default=None)
    google = db.Column(db.String(255), default=None)
    linkedin = db.Column(db.String(255), default=None)
    skype = db.Column(db.String(255), default=None)
    whatsapp = db.Column(db.String(255), default=None)
    instagram = db.Column(db.String(255), default=None)

    # ✅ New columns
    github = db.Column(db.String(255), default=None)        # GitHub profile URL
    dob = db.Column(db.Date, nullable=True)                 # Date of Birth
    pob = db.Column(db.String(255), default=None)           # Place of Birth
    gender = db.Column(db.String(20), default=None)         # Gender
 
    # Relationships
    # Relationships with cascading deletes
   

    def __repr__(self):
        return f"<User {self.username}>"


# -------------------------------
# ------- 3.  Footer Table -----
# -------------------------------
class SiteData(db.Model):
    __tablename__ = 'site_data'

    id = db.Column(db.Integer, primary_key=True)
    group_name = db.Column(db.String(255), nullable=False)
    address = db.Column(db.String(255), nullable=False)
    short_desc = db.Column(db.Text, nullable=True)
    long_desc = db.Column(db.Text, nullable=True)
    head_image = db.Column(db.String(255), nullable=True)
    image_success = db.Column(db.String(255), nullable=True)
    about_image = db.Column(db.String(255), nullable=True)
    success_desc = db.Column(db.Text, nullable=True)
    video_url = db.Column(db.String(255), nullable=True)
    phone1 = db.Column(db.String(15), nullable=False)
    phone2 = db.Column(db.String(15), nullable=True)
    email = db.Column(db.String(100), nullable=True)
    facebook = db.Column(db.String(255), nullable=True)
    twitter = db.Column(db.String(255), nullable=True)
    instagram = db.Column(db.String(255), nullable=True)
    dribbble = db.Column(db.String(255), nullable=True)
    logo = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f"<SiteData {self.id}>"


# -------------------------------

# ------- 4. Team Membership ----
