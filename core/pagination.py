"""Safe pagination parameters for SQLAlchemy query objects."""
def page_args(page_value,per_page_value,default=12,maximum=100):
    try: page=max(1,int(page_value))
    except (TypeError,ValueError): page=1
    try: per_page=int(per_page_value)
    except (TypeError,ValueError): per_page=default
    return page,min(maximum,max(1,per_page))

def paginate(items,page,per_page):
    start=(page-1)*per_page
    return items[start:start+per_page]
