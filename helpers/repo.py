from helpers.client import run_query
from config import INDIAN_COUNTRY_ID, INDIAN_CURRENCY_ID, LARGE_SKUS_CREDIT_MINIMUM_LIMIT


def set_large_skus_unregular():
    query = '''
        mutation set_large_sku_details($credit: Int!) {
            update_sales_sku(
                where: { credit_attributes: { number_of_credits: { _gt: $credit } } }
                _set: { enabled_for_regular: false }
            ) {
                affected_rows
                returning {
                    id
                }
            }
        }
    '''
    variables = {
        'credit': LARGE_SKUS_CREDIT_MINIMUM_LIMIT
    }
    response = run_query(query, variables)
    return response.get('update_sales_sku').get('returning')


def insert_sales_sku_details(sku_details):
    query = '''
        mutation insert_sales_sku_details($objects: [sales_sku_insert_input!]!) {
            insert_sales_sku(objects: $objects) {
                affected_rows
                returning {
                    id
                    name
                }
            }
        }
    '''
    variables = _get_insert_sku_variables(sku_details)
    response = run_query(query, variables)
    return response.get('insert_sales_sku').get('returning')


def insert_sales_sku_credit_attributes(sales_sku_credits_attributes_details):
    query = '''
        mutation insert_sales_sku_credit_attributes(
            $objects: [sales_sku_credit_attributes_insert_input!]!
        ) {
            insert_sales_sku_credit_attributes(
                objects: $objects
            ) {
                affected_rows
                returning {
                    id
                }
            }
        }
    '''
    variables = {
        'objects': sales_sku_credits_attributes_details
    }
    response = run_query(query, variables)
    return response


def _get_sku_template(sku):
    sku_template = {
        'name': sku['Pack Name'],
        'is_active': True,
        'enabled_for_unassisted': False,
        'enabled_for_regular': True,
        'enabled_for_upsell': False,
        'sku_countries': {
            'data': [
                {
                    'country_id': INDIAN_COUNTRY_ID,
                    'is_active': True,
                    'enabled_for_unassisted': False,
                    'enabled_for_premium': True,
                    'sku_prices': {
                        'data': [
                            {
                                'currency_id': INDIAN_CURRENCY_ID,
                                'selling_price': sku['List price'],
                                'discount_price': sku['Disc Price'],
                                'is_active': True
                            }
                        ]
                    }
                }
            ]
        }
    }
    return sku_template


def _get_insert_sku_variables(sku_details):
    sales_sku_data = {
        'objects': [_get_sku_template(sku) for sku in sku_details]
    }
    return sales_sku_data
