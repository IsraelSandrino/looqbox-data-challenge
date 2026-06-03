-- Tabela de cadastro de lojistas contendo: nome, data de inicio da unidade, categoria
select
	*
from
	data_store_cad dsc
limit
	10
	-- Tabela de vendas de produtos por lojistas contendo: valor da venda, data e quantidade vendida
select
	*
from
	data_store_sales dss
limit
	10
	-- As duas tabelas possuem "STORE_CODE" possível join
select
	*
from
	data_store_cad dsc
	join data_store_sales dss on dss.STORE_CODE = dsc.STORE_CODE
	-- Join validado e funcionando	
	-- As colunas que realmente importam são dsc.store_name, dsc.business_name, dss.date, dss.sales_value, dss.sales_qty
	-- Vou partir do pressuposto que dsc.start_date é a data de abertura da localidade/loja então não irei utilizar
select
	dsc.STORE_NAME,
	dsc.BUSINESS_NAME,
	dss.`DATE`,
	dss.SALES_VALUE,
	dss.SALES_QTY
from
	data_store_cad dsc
	join data_store_sales dss on dss.STORE_CODE = dsc.STORE_CODE
where
	dss.`DATE` between '2019-10-01' and '2019-12-31'
order by
	dsc.STORE_NAME
	-- Acredito que TM seja ticket médio, portanto é o valor total da venda divido pela quantidade total vendida
	-- Ou seja, SUM(SALES_VALUE) / SUM(SALES_QTY)
select
	dsc.STORE_NAME as loja,
	dsc.BUSINESS_NAME as categoria,
	round(sum(dss.SALES_VALUE) / sum(dss.SALES_QTY), 2) as tm
from
	data_store_cad dsc
	join data_store_sales dss on dss.STORE_CODE = dsc.STORE_CODE
where
	dss.`DATE` between '2019-10-01' and '2019-12-31'
group by
	dsc.STORE_NAME,
	dsc.BUSINESS_NAME
order by
	dsc.STORE_NAME
	-- Finalizando a tabela com tratamento de dados para os campos de lojas e categorias
select
	case dsc.STORE_NAME
		when 'Sao Paulo' then 'São Paulo'
		when 'Tokio' then 'Tóquio'
		when 'Belem' then 'Belém'
		when 'Berlin' then 'Berlim'
		when 'New York' then 'Nova Iorque'
		when 'London' then 'Londres'
		else dsc.STORE_NAME
	end as Loja,
	dsc.BUSINESS_NAME as Categoria,
	round(sum(dss.SALES_VALUE) / sum(dss.SALES_QTY), 2) as TM
from
	data_store_cad dsc
	join data_store_sales dss on dss.STORE_CODE = dsc.STORE_CODE
where
	dss.DATE between '2019-10-01' and '2019-12-31'
group by
	dsc.STORE_NAME,
	dsc.BUSINESS_NAME
order by
	dsc.STORE_NAME;