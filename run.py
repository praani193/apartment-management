from app.routes.user_routes import user_bp
from app.routes.apartment_routes import apartment_bp
from app.routes.expense_routes import expense_bp
from app.routes.invoice_routes import invoice_bp

app.register_blueprint(user_bp)
app.register_blueprint(apartment_bp)
app.register_blueprint(expense_bp)
app.register_blueprint(invoice_bp)