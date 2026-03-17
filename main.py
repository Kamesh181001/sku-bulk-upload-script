from helpers import repo
import csv
from config import CHUNKS_LIMIT, FILENAME


def _divide_in_chunks(records, chunk_size):
    for i in range(0, len(records), chunk_size):
        yield records[i:i + chunk_size]


def _get_sku_details(filename):
    try:
        with open(filename) as csvfile:
            reader = csv.reader(csvfile)
            headers = next(reader)
            rows = [row for row in reader]

        KG_G4_list_details = list(
            map(lambda row: dict(zip(headers, row)), rows))
        return KG_G4_list_details
    except Exception as err:
        print('Error reading file: ', err)
        return []


def _get_sku_credits(inserted_sku_detail, sku_details):
    sku_detail = list(filter(
        lambda sku_detail: sku_detail['Pack Name'] == inserted_sku_detail['name'], sku_details))[0]
    return sku_detail['Credits']


def _insert_skus_in_sales_sku_credit_attributes(inserted_sku_details, sku_details):
    data_for_sales_sku_credit_attributes = [{
        'sku_id': inserted_sku_detail['id'],
        'number_of_credits': _get_sku_credits(inserted_sku_detail, sku_details)
    } for inserted_sku_detail in inserted_sku_details]

    print('\n Sku Credit Atributes To Be Updated : ',
          data_for_sales_sku_credit_attributes)
    response = repo.insert_sales_sku_credit_attributes(
        data_for_sales_sku_credit_attributes)
    return response


def _insert_skus(sku_details):

    for sku_details_in_chunks in _divide_in_chunks(sku_details, CHUNKS_LIMIT):

        print('\n Sku Details To Be Updated : ', sku_details_in_chunks)
        inserted_sku_details = repo.insert_sales_sku_details(
            sku_details_in_chunks)
        print('\n Inserted Sku Response : ', inserted_sku_details)

        response = _insert_skus_in_sales_sku_credit_attributes(
            inserted_sku_details, sku_details_in_chunks)

        print('\n Inserted Sku Credits Response : ', response)

    print('\n All Skus Are Inserted')


def main():

    response = repo.set_large_skus_unregular()
    print('\n Skus Ids Of Regular Flow Get False', response)

    sku_details = _get_sku_details(FILENAME)
    print('Skus Details From File', sku_details)

    _insert_skus(sku_details)


main()
