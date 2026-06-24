from flask import Blueprint, render_template
from app.utils.data_loader import get_person, get_people

home_bp = Blueprint(
    'home',
    __name__,
    url_prefix='/'
)

@home_bp.route('/')
def home_index():

    pessoas = get_people()

    return render_template(
        'pages/index.html',
        pessoas=pessoas
    )



@home_bp.route('/edson')
def family_dad():
    

    pessoa = get_person("02")
    print("=" * 50)
    print(pessoa)
    print("=" * 50)

    return render_template(
        'pages/family/dad.html',
        pessoa=pessoa
    )


@home_bp.route('/mj')
def family_mom():

    pessoa = get_person("01")

    return render_template(
        'pages/family/mom.html',
        pessoa=pessoa
    )


@home_bp.route('/oldest-daughter')
def oldest_daughter():

    pessoa = get_person("05")

    return render_template(
        'pages/family/oldest_daughter.html',
        pessoa=pessoa
    )


@home_bp.route('/middle-son')
def middle_son():

    pessoa = get_person("04")

    return render_template(
        'pages/family/middle_son.html',
        pessoa=pessoa
    )


@home_bp.route('/youngest-child')
def youngest_child():

    pessoa = get_person("03")

    return render_template(
        'pages/family/youngest_child.html',
        pessoa=pessoa
    )