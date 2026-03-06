from typing import List, Optional
from uuid import UUID, uuid4

from sqlmodel import Field, Relationship, SQLModel


class ProductCategory(SQLModel, table=True):
    product_id: UUID = Field(foreign_key="product.id", primary_key=True)
    category_id: UUID = Field(foreign_key="category.id", primary_key=True)


class Product(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    description: str
    price: float
    image: str

    # Relationships
    categories: List["Category"] = Relationship(back_populates="products", link_model=ProductCategory)
    orders: List["Order"] = Relationship(back_populates="product")
    cart_items: List["Cart"] = Relationship(back_populates="product")
    reviews: List["Review"] = Relationship(back_populates="product")
    wishlists: List["Wishlist"] = Relationship(back_populates="product")


class Customer(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str
    password: str
    address: str
    phone: str

    # Relationships
    orders: List["Order"] = Relationship(back_populates="customer")
    cart_items: List["Cart"] = Relationship(back_populates="customer")
    reviews: List["Review"] = Relationship(back_populates="customer")
    wishlists: List["Wishlist"] = Relationship(back_populates="customer")


class Order(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    customer_id: UUID = Field(foreign_key="customer.id")
    product_id: UUID = Field(foreign_key="product.id")
    quantity: int
    total_price: float

    # Relationships
    customer: Optional[Customer] = Relationship(back_populates="orders")
    product: Optional[Product] = Relationship(back_populates="orders")
    payment: Optional["Payment"] = Relationship(back_populates="order")


class Cart(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    customer_id: UUID = Field(foreign_key="customer.id")
    product_id: UUID = Field(foreign_key="product.id")
    quantity: int

    # Relationships
    customer: Optional[Customer] = Relationship(back_populates="cart_items")
    product: Optional[Product] = Relationship(back_populates="cart_items")


class Review(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    customer_id: UUID = Field(foreign_key="customer.id")
    product_id: UUID = Field(foreign_key="product.id")
    rating: int
    comment: str

    # Relationships
    customer: Optional[Customer] = Relationship(back_populates="reviews")
    product: Optional[Product] = Relationship(back_populates="reviews")


class Category(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    description: str
    image: str

    # Relationships
    products: List[Product] = Relationship(back_populates="categories", link_model=ProductCategory)


class Wishlist(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    customer_id: UUID = Field(foreign_key="customer.id")
    product_id: UUID = Field(foreign_key="product.id")

    # Relationships
    customer: Optional[Customer] = Relationship(back_populates="wishlists")
    product: Optional[Product] = Relationship(back_populates="wishlists")


class DeliveryPartner(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str
    phone: str
    company_name: str


class Payment(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    order_id: UUID = Field(foreign_key="order.id")
    payment_method: str
    amount: float
    status: str

    # Relationships
    order: Optional[Order] = Relationship(back_populates="payment")


class Seller(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str
    password: str
    address: str
    phone: str

    # Relationships
    products: List[Product] = Relationship(back_populates="seller")


    Product.seller = Relationship(back_populates="products")

class Admin(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    email: str
    password: str


class SupportTicket(SQLModel, table=True):
    id: UUID = Field(default_factory=uuid4, primary_key=True)
    customer_id: UUID = Field(foreign_key="customer.id")
    subject: str
    description: str
    status: str

    # Relationships
    customer: Optional[Customer] = Relationship(back_populates="support_tickets")