import type { Actions, PageServerLoad } from './$types';
import { env } from '$env/dynamic/private';
import { env as envPub } from '$env/dynamic/public';

import type { Ticket } from '$lib/model/ticket';

import { fail } from '@sveltejs/kit';
import { promises as fs } from 'fs';
import { parse } from 'csv-parse/sync';
import { toast } from 'svelte-sonner';

export const load: PageServerLoad = async ({}) => {
	const ticket_path = env.TICKET_PATH ?? '../tickets';
	const ticket_file = await fs.readFile(`${ticket_path}.csv`);
	const tickets: Ticket[] = parse(ticket_file, { columns: true }).map((row: any) => ({
		iid: row['Issue ID'],
		title: row['Title'],
		description: row['Description']
	}));
	return { tickets };
};

export const actions = {
	default: async ({ request }) => {
		const API_URL = envPub.PUBLIC_API_URL ?? 'http://localhost:3000';
		const data = await request.formData();
		const user_name = data.get('user_name')?.toString();
		const json = data.get('json')?.toString();

		if (!user_name || !json) {
			return fail(400, {
				success: false
			});
		}

		const response = await fetch(`${API_URL}/ticket/submit_estimates`, {
			method: 'POST',
			headers: {
				'Content-Type': 'application/json'
			},
			body: json
		});
		if (response.ok) {
			return { success: true };
		} else {
			return fail(401, { success: false });
		}
	}
} satisfies Actions;
