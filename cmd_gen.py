from pathlib import Path
import yaml
import arrow
import jinja2
import shutil

br = breakpoint


def _gen_file(ctx, app, temp_params, auto_params, template_p, output_p):
    # Use jinja2 to render the template

    template = jinja2.Environment(
        loader=jinja2.FileSystemLoader(template_p.parent)
    ).get_template(template_p.name)

    output = template.render(
        temp_params,
        auto=auto_params,
        authorEmail=ctx.cfg["authorEmail"],
        authorName=ctx.cfg["authorName"],
        appName=app["appName"],
        appExpandedName=app["appExpandedName"],
        appDescription=app["appDescription"],
        usages=app["usages"],
    )
    with open(output_p, "w", encoding="utf-8") as f:
        f.write(output)

    print(f"Generated {output_p}")


def _handle_app(ctx, build_p, app):

    # Foreach command build auto.

    for command in app["templateParams"]["commands"]:
        command["auto"] = {
            "name": command["name"].replace("-", "_"),
            "name2": command["name"].capitalize(),
        }

    # Build auto_params

    auto_params = {"today": arrow.now().format("YYYY/M/D")}

    build_package_p = build_p / app["packageName"]
    build_package_p.mkdir(parents=True, exist_ok=True)

    # Generate the Python file for the app

    temp_python_p = Path(ctx.cfg["templatesDir"]) / app["template"]["python"]
    python_p = build_package_p / f"{app['appName']}.py"
    _gen_file(ctx, app, app["templateParams"], auto_params, temp_python_p, python_p)

    # Generate config.yaml

    temp_config_p = Path(ctx.cfg["templatesDir"]) / app["template"]["config"]
    config_p = build_package_p / "config.yaml"
    _gen_file(ctx, app, app["templateParams"], auto_params, temp_config_p, config_p)

    # Foreach command in app['commands'], generate the command python file

    for command in app["templateParams"]["commands"]:
        temp_cmd_p = Path(ctx.cfg["templatesDir"]) / app["template"]["pythonCommand"]
        cmd_p = build_package_p / f"cmd_{command['auto']['name']}.py"
        cmd_auto_params = auto_params.copy()
        cmd_auto_params["name"] = command["name"].capitalize()
        _gen_file(ctx, app, command, cmd_auto_params, temp_cmd_p, cmd_p)


def handle(ctx):

    # Remove the build directory if it exists, then create it again

    build_p = Path(ctx.cfg["buildDir"])

    if build_p.exists():
        shutil.rmtree(build_p)

    build_p.mkdir(parents=True, exist_ok=True)

    for file in build_p.glob("*"):
        if file.is_file():
            file.unlink()

    apps_p = Path(ctx.cfg["appsDir"]) / ctx.params["apps"]
    apps = yaml.safe_load(apps_p.read_text(encoding="utf-8"))

    for app in apps:
        _handle_app(ctx, build_p, app)
