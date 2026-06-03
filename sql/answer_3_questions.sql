-- tabela de cadastro de produtos
select * from data_product dp
limit 5

-- tabela de venda de produtos individualmente
select * from data_product_sales dps 
limit 10

-- tabela de cadastro de lojistas
select * from data_store_cad dsc 
limit 5

-- tabela de venda de produtos por lojistas
select * from data_store_sales dss 
limit 10

# Desafio SQL 1: 10 produtos mais caros da empresa
select
	distinct(dp.PRODUCT_NAME),
	round(dp.PRODUCT_VAL, 0) as PRODUCT_VAL_FORMATED
from 
	data_product dp
order by 
	PRODUCT_VAL_FORMATED desc
limit 10;

# Desafio 2: Quais sessões os departamentos de BEBIDA e PADARIA possuem?
select distinct
	dp.DEP_COD,
	dp.DEP_NAME
from
	data_product dp
order by
	dp.DEP_COD asc;
	
select distinct
	dp.DEP_NAME,
	dp.SECTION_NAME
from data_product dp
where dp.DEP_NAME regexp 'BEBIDA|PADARIA' 
order by dp.DEP_NAME asc;

# Desafio 3: Total de vendas de produtos por business area no 1° trimestre de 2019
select 
	MIN(dps.`DATE` ),
	MAX(dps.`DATE`)
from data_product_sales dps

-- O período vai de 23/11/2024 até 31/12/2019

select
	distinct(dsc.BUSINESS_NAME),
	format(sum(dps.SALES_VALUE), 2) as  TOTAL_SALES_OF_PRODUCT
from 
	data_product_sales dps 
inner join 
	data_store_cad dsc ON dsc.STORE_CODE = dps.STORE_CODE
where
	dps.`DATE` between '2019-01-01' and '2019-03-31' 
group by 
	dsc.BUSINESS_NAME
order by
	TOTAL_SALES_OF_PRODUCT desc;
