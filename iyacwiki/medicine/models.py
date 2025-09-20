from django.db import models


class DrugProductDetail(models.Model):
    item_seq = models.BigIntegerField(db_column='ITEM_SEQ', primary_key=True)  # Field name made lowercase.
    item_name = models.TextField(db_column='ITEM_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_name = models.TextField(db_column='ENTP_NAME', blank=True, null=True)  # Field name made lowercase.
    item_permit_date = models.FloatField(db_column='ITEM_PERMIT_DATE', blank=True, null=True)  # Field name made lowercase.
    cnsgn_manuf = models.TextField(db_column='CNSGN_MANUF', blank=True, null=True)  # Field name made lowercase.
    etc_otc_code = models.TextField(db_column='ETC_OTC_CODE', blank=True, null=True)  # Field name made lowercase.
    chart = models.TextField(db_column='CHART', blank=True, null=True)  # Field name made lowercase.
    bar_code = models.TextField(db_column='BAR_CODE', blank=True, null=True)  # Field name made lowercase.
    material_name = models.TextField(db_column='MATERIAL_NAME', blank=True, null=True)  # Field name made lowercase.
    ee_doc_id = models.TextField(db_column='EE_DOC_ID', blank=True, null=True)  # Field name made lowercase.
    ud_doc_id = models.TextField(db_column='UD_DOC_ID', blank=True, null=True)  # Field name made lowercase.
    nb_doc_id = models.TextField(db_column='NB_DOC_ID', blank=True, null=True)  # Field name made lowercase.
    insert_file = models.TextField(db_column='INSERT_FILE', blank=True, null=True)  # Field name made lowercase.
    storage_method = models.TextField(db_column='STORAGE_METHOD', blank=True, null=True)  # Field name made lowercase.
    valid_term = models.TextField(db_column='VALID_TERM', blank=True, null=True)  # Field name made lowercase.
    reexam_target = models.TextField(db_column='REEXAM_TARGET', blank=True, null=True)  # Field name made lowercase.
    reexam_date = models.TextField(db_column='REEXAM_DATE', blank=True, null=True)  # Field name made lowercase.
    pack_unit = models.TextField(db_column='PACK_UNIT', blank=True, null=True)  # Field name made lowercase.
    edi_code = models.TextField(db_column='EDI_CODE', blank=True, null=True)  # Field name made lowercase.
    permit_kind_name = models.TextField(db_column='PERMIT_KIND_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_no = models.BigIntegerField(db_column='ENTP_NO', blank=True, null=True)  # Field name made lowercase.
    make_material_flag = models.TextField(db_column='MAKE_MATERIAL_FLAG', blank=True, null=True)  # Field name made lowercase.
    newdrug_class_name = models.TextField(db_column='NEWDRUG_CLASS_NAME', blank=True, null=True)  # Field name made lowercase.
    induty_type = models.TextField(db_column='INDUTY_TYPE', blank=True, null=True)  # Field name made lowercase.
    cancel_date = models.FloatField(db_column='CANCEL_DATE', blank=True, null=True)  # Field name made lowercase.
    cancel_name = models.TextField(db_column='CANCEL_NAME', blank=True, null=True)  # Field name made lowercase.
    change_date = models.FloatField(db_column='CHANGE_DATE', blank=True, null=True)  # Field name made lowercase.
    narcotic_kind_code = models.TextField(db_column='NARCOTIC_KIND_CODE', blank=True, null=True)  # Field name made lowercase.
    gbn_name = models.TextField(db_column='GBN_NAME', blank=True, null=True)  # Field name made lowercase.
    total_content = models.TextField(db_column='TOTAL_CONTENT', blank=True, null=True)  # Field name made lowercase.
    ee_doc_data = models.TextField(db_column='EE_DOC_DATA', blank=True, null=True)  # Field name made lowercase.
    ud_doc_data = models.TextField(db_column='UD_DOC_DATA', blank=True, null=True)  # Field name made lowercase.
    nb_doc_data = models.TextField(db_column='NB_DOC_DATA', blank=True, null=True)  # Field name made lowercase.
    pn_doc_data = models.TextField(db_column='PN_DOC_DATA', blank=True, null=True)  # Field name made lowercase.
    main_item_ingr = models.TextField(db_column='MAIN_ITEM_INGR', blank=True, null=True)  # Field name made lowercase.
    ingr_name = models.TextField(db_column='INGR_NAME', blank=True, null=True)  # Field name made lowercase.
    atc_code = models.TextField(db_column='ATC_CODE', blank=True, null=True)  # Field name made lowercase.
    item_eng_name = models.TextField(db_column='ITEM_ENG_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_eng_name = models.TextField(db_column='ENTP_ENG_NAME', blank=True, null=True)  # Field name made lowercase.
    main_ingr_eng = models.TextField(db_column='MAIN_INGR_ENG', blank=True, null=True)  # Field name made lowercase.
    bizrno = models.FloatField(db_column='BIZRNO', blank=True, null=True)  # Field name made lowercase.
    rare_drug_yn = models.TextField(db_column='RARE_DRUG_YN', blank=True, null=True)  # Field name made lowercase.
    ee_doc_text = models.TextField(db_column='EE_DOC_TEXT', blank=True, null=True)  # Field name made lowercase.
    ud_doc_text = models.TextField(db_column='UD_DOC_TEXT', blank=True, null=True)  # Field name made lowercase.
    nb_doc_text = models.TextField(db_column='NB_DOC_TEXT', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'drug_product_detail'


class DrugProductList(models.Model):
    item_seq = models.BigIntegerField(db_column='ITEM_SEQ', primary_key=True)  # Field name made lowercase.
    item_name = models.TextField(db_column='ITEM_NAME', blank=True, null=True)  # Field name made lowercase.
    item_eng_name = models.TextField(db_column='ITEM_ENG_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_name = models.TextField(db_column='ENTP_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_eng_name = models.TextField(db_column='ENTP_ENG_NAME', blank=True, null=True)  # Field name made lowercase.
    entp_seq = models.BigIntegerField(db_column='ENTP_SEQ', blank=True, null=True)  # Field name made lowercase.
    entp_no = models.BigIntegerField(db_column='ENTP_NO', blank=True, null=True)  # Field name made lowercase.
    item_permit_date = models.FloatField(db_column='ITEM_PERMIT_DATE', blank=True, null=True)  # Field name made lowercase.
    induty = models.TextField(db_column='INDUTY', blank=True, null=True)  # Field name made lowercase.
    prdlst_stdr_code = models.BigIntegerField(db_column='PRDLST_STDR_CODE', blank=True, null=True)  # Field name made lowercase.
    spclty_pblc = models.TextField(db_column='SPCLTY_PBLC', blank=True, null=True)  # Field name made lowercase.
    prduct_type = models.TextField(db_column='PRDUCT_TYPE', blank=True, null=True)  # Field name made lowercase.
    prduct_prmisn_no = models.BigIntegerField(db_column='PRDUCT_PRMISN_NO', blank=True, null=True)  # Field name made lowercase.
    item_ingr_name = models.TextField(db_column='ITEM_INGR_NAME', blank=True, null=True)  # Field name made lowercase.
    item_ingr_cnt = models.FloatField(db_column='ITEM_INGR_CNT', blank=True, null=True)  # Field name made lowercase.
    big_prdt_img_url = models.TextField(db_column='BIG_PRDT_IMG_URL', blank=True, null=True)  # Field name made lowercase.
    permit_kind_code = models.TextField(db_column='PERMIT_KIND_CODE', blank=True, null=True)  # Field name made lowercase.
    cancel_date = models.FloatField(db_column='CANCEL_DATE', blank=True, null=True)  # Field name made lowercase.
    cancel_name = models.TextField(db_column='CANCEL_NAME', blank=True, null=True)  # Field name made lowercase.
    edi_code = models.TextField(db_column='EDI_CODE', blank=True, null=True)  # Field name made lowercase.
    bizrno = models.FloatField(db_column='BIZRNO', blank=True, null=True)  # Field name made lowercase.
    chosung = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'drug_product_list'


class EasyDrugInfo(models.Model):
    entpname = models.TextField(db_column='entpName', blank=True, null=True)  # Field name made lowercase.
    itemname = models.TextField(db_column='itemName', blank=True, null=True)  # Field name made lowercase.
    itemseq = models.BigIntegerField(db_column='itemSeq', primary_key=True)  # Field name made lowercase.
    efcyqesitm = models.TextField(db_column='efcyQesitm', blank=True, null=True)  # Field name made lowercase.
    usemethodqesitm = models.TextField(db_column='useMethodQesitm', blank=True, null=True)  # Field name made lowercase.
    atpnwarnqesitm = models.TextField(db_column='atpnWarnQesitm', blank=True, null=True)  # Field name made lowercase.
    atpnqesitm = models.TextField(db_column='atpnQesitm', blank=True, null=True)  # Field name made lowercase.
    intrcqesitm = models.TextField(db_column='intrcQesitm', blank=True, null=True)  # Field name made lowercase.
    seqesitm = models.TextField(db_column='seQesitm', blank=True, null=True)  # Field name made lowercase.
    depositmethodqesitm = models.TextField(db_column='depositMethodQesitm', blank=True, null=True)  # Field name made lowercase.
    opende = models.TextField(db_column='openDe', blank=True, null=True)  # Field name made lowercase.
    updatede = models.TextField(db_column='updateDe', blank=True, null=True)  # Field name made lowercase.
    itemimage = models.TextField(db_column='itemImage', blank=True, null=True)  # Field name made lowercase.
    bizrno = models.BigIntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'easy_drug_info'

class SummaryDrugInfo(models.Model):
    item_seq = models.BigIntegerField(db_column='ITEM_SEQ', primary_key=True)  # Field name made lowercase.
    ud_all = models.TextField(db_column='UD_ALL', blank=True, null=True)  # Field name made lowercase.
    ud_old = models.TextField(db_column='UD_OLD', blank=True, null=True)  # Field name made lowercase.
    ud_pregnant = models.TextField(db_column='UD_PREGNANT', blank=True, null=True)  # Field name made lowercase.
    ud_young = models.TextField(db_column='UD_YOUNG', blank=True, null=True)  # Field name made lowercase.
    ud_disease = models.TextField(db_column='UD_DISEASE', blank=True, null=True)  # Field name made lowercase.
    nb_all = models.TextField(db_column='NB_ALL', blank=True, null=True)  # Field name made lowercase.
    nb_old = models.TextField(db_column='NB_OLD', blank=True, null=True)  # Field name made lowercase.
    nb_pregnant = models.TextField(db_column='NB_PREGNANT', blank=True, null=True)  # Field name made lowercase.
    nb_young = models.TextField(db_column='NB_YOUNG', blank=True, null=True)  # Field name made lowercase.
    nb_disease = models.TextField(db_column='NB_DISEASE', blank=True, null=True)  # Field name made lowercase.
    
    class Meta:
        managed = False
        db_table = 'summary_drug_info'
